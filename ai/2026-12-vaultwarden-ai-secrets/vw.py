#!/usr/bin/env python3
"""Use secrets from Vaultwarden via the Bitwarden CLI without printing them.

  vw.py <privat|firma> unlock                      you only, in your own terminal
  vw.py <privat|firma> lock
  vw.py <privat|firma> list [search]               entry names only
  vw.py <privat|firma> put NAME --generate [--user U] [--folder F]
  vw.py <privat|firma> put NAME --from-file PATH [--user U] [--folder F] [--update]
  vw.py <privat|firma> put-ssh NAME --key PATH [--folder F]      needs PATH.pub
  vw.py <privat|firma> put-files NAME --file PATH [--file PATH ...] [--folder F]
  vw.py <privat|firma> run -e VAR=NAME [-e ...] -- command args
"""
import base64, json, os, pathlib, re, secrets, shutil, subprocess, sys, time, urllib.parse

# Your server addresses: one profile per vault
SERVERS = {"privat": "https://vault.example.com", "firma": "https://vault.example.org"}
# Access locks itself after this many hours
MAX_HOURS = 8


def die(msg):
    sys.exit("vw: " + msg)


def paths(profile):
    # Each profile has its own login data and session
    base = pathlib.Path.home() / ".config" / "vw" / profile
    base.mkdir(parents=True, exist_ok=True)
    return base, base / "session"


def bw(profile, *args, session=True, data=None, interactive=False):
    """Call the Bitwarden CLI and return its output."""
    exe = os.environ.get("VW_BW") or shutil.which("bw")
    if not exe:
        die("Bitwarden CLI 'bw' is not installed")
    base, sfile = paths(profile)
    env = dict(os.environ, BITWARDENCLI_APPDATA_DIR=str(base))
    env.pop("BW_SESSION", None)
    if session:
        if not sfile.exists():
            die(f"locked - run in your own terminal: python vw.py {profile} unlock")
        # Delete an expired session instead of using it
        if time.time() - sfile.stat().st_mtime > MAX_HOURS * 3600:
            sfile.unlink()
            bw(profile, "lock", session=False)
            die(f"session expired - run: python vw.py {profile} unlock")
        env["BW_SESSION"] = sfile.read_text().strip()
    cmd = ([sys.executable] if exe.endswith(".py") else []) + [exe, *args]
    if not interactive:
        cmd.append("--nointeraction")  # never wait silently for input
    r = subprocess.run(cmd, env=env, input=data, text=True, encoding="utf-8",
                       stdout=subprocess.PIPE, stderr=None if interactive else subprocess.PIPE)
    if r.returncode:
        die(f"bw {args[0]} failed: {(r.stderr or '').strip()[:300]}")
    return r.stdout.strip()


def encode(item):
    # bw expects Base64; data goes via stdin, never as an argument
    return base64.b64encode(json.dumps(item).encode()).decode()


def find(profile, name):
    # Only the exact name counts, stop on duplicates
    hits = [i for i in json.loads(bw(profile, "list", "items", "--search", name)) if i["name"] == name]
    if len(hits) > 1:
        die(f"more than one item named {name!r}")
    return hits[0] if hits else None


def opt(args, flag):
    if flag in args:
        i = args.index(flag)
        if i + 1 >= len(args):
            die(flag + " needs a value")
        return args[i + 1]


def folder_id(profile, folder):
    ids = [f["id"] for f in json.loads(bw(profile, "list", "folders"))
           if f["name"].casefold() == folder.casefold()]
    if len(ids) != 1:
        die(f"folder {folder!r} not found or not unique")
    return ids[0]


def new_item(profile, args, item):
    """Shared checks for all put commands: no duplicates, optional folder."""
    if find(profile, item["name"]):
        die("item exists - choose another name")
    if opt(args, "--folder"):
        item["folderId"] = folder_id(profile, opt(args, "--folder"))
    return item


def mask(data, values):
    # Replace the value and common encodings, longest first
    # This catches accidents, not deliberate disguise
    forms = set()
    for v in values:
        # Windows programs often do not write umlauts as UTF-8
        for enc in ("utf-8", "cp1252", "cp850", "utf-16-le"):
            try:
                raw = v.encode(enc)
            except UnicodeEncodeError:
                continue
            forms |= {raw, raw.hex().encode()}
            for tail in (b"", b"\n", b"\r\n"):
                for f in (base64.b64encode, base64.urlsafe_b64encode):
                    forms |= {f(raw + tail), f(raw + tail).rstrip(b"=")}
        urls = {urllib.parse.quote(v, safe=""), urllib.parse.quote(v), urllib.parse.quote_plus(v)}
        urls |= {re.sub(r"%[0-9A-F]{2}", lambda m: m[0].lower(), u) for u in urls}
        texts = urls | {json.dumps(v)[1:-1], json.dumps(v, ensure_ascii=False)[1:-1], repr(v)[1:-1]}
        forms |= {t.encode() for t in texts}
        forms |= {line.strip().encode() for line in v.splitlines() if len(line.strip()) >= 8}
    for f in sorted(forms, key=len, reverse=True):
        if f:
            data = data.replace(f, b"***")
    return data


def main(argv):
    if len(argv) < 2 or argv[0] not in SERVERS:
        die(__doc__)
    profile, action, args = argv[0], argv[1], argv[2:]
    base, sfile = paths(profile)

    # Do not silently ignore mistyped options
    known = {"put": {"--generate", "--from-file", "--user", "--folder", "--update"},
             "put-ssh": {"--key", "--folder"}, "put-files": {"--file", "--folder"}}
    if action in known:
        unknown = [a for a in args if a.startswith("--") and a not in known[action]]
        if unknown:
            die("unknown option: " + unknown[0])
        if args and args[0].startswith("--"):
            die(action + " needs a name before the options")

    if action == "unlock":
        # Only a human at a terminal may unlock
        if not sys.stdin.isatty():
            die("unlock must be run by you in an interactive terminal")
        status = json.loads(bw(profile, "status", session=False) or "{}").get("status")
        if status == "unauthenticated":
            bw(profile, "config", "server", SERVERS[profile], session=False)
            bw(profile, "login", session=False, interactive=True)
        key = bw(profile, "unlock", "--raw", session=False, interactive=True)
        if not key:
            die("unlock failed")
        # On Linux and macOS readable by you only; on Windows your user profile protects the file
        sfile.unlink(missing_ok=True)
        fd = os.open(sfile, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        os.write(fd, key.encode())
        os.close(fd)
        bw(profile, "sync")
        print(f"unlocked for {MAX_HOURS} hours")

    elif action == "lock":
        sfile.unlink(missing_ok=True)
        bw(profile, "lock", session=False)
        print("locked")

    elif action == "list":
        # Names only, never values
        bw(profile, "sync")
        extra = ["--search", args[0]] if args else []
        for item in json.loads(bw(profile, "list", "items", *extra)):
            print(item["name"])

    elif action == "put":
        if not args:
            die("put needs a name")
        name, src = args[0], opt(args, "--from-file")
        if bool(src) == ("--generate" in args):
            die("use exactly one of --generate or --from-file")
        # Generate or read from a file, never from the command line
        try:
            # utf-8-sig removes an invisible BOM at the start of the file
            value = (pathlib.Path(src).read_text(encoding="utf-8-sig").rstrip("\r\n") if src
                     else secrets.token_urlsafe(32))
        except (OSError, UnicodeError):
            die("cannot read the file - it must exist and be UTF-8 text")
        if not value:
            die("empty secret")
        bw(profile, "sync")
        old = find(profile, name)
        # Overwrite only when explicitly requested
        if old and "--update" not in args:
            die("item exists - pass --update to replace its password")
        item = old or {"type": 1, "name": name, "notes": None, "login": {}}
        item["login"] = item.get("login") or {}
        item["login"]["password"] = value
        if opt(args, "--user"):
            item["login"]["username"] = opt(args, "--user")
        if opt(args, "--folder"):
            item["folderId"] = folder_id(profile, opt(args, "--folder"))
        if old:
            bw(profile, "edit", "item", old["id"], data=encode(item))
        else:
            bw(profile, "create", "item", data=encode(item))
        print(("updated: " if old else "stored: ") + name)

    elif action == "put-ssh":
        src = opt(args, "--key")
        if not args or not src:
            die("usage: put-ssh NAME --key PATH [--folder F]")
        name, key = args[0], pathlib.Path(src).expanduser()
        pub = pathlib.Path(str(key) + ".pub")
        if not key.is_file() or not pub.is_file():
            die("need the private key file and its .pub file")
        fp = subprocess.run(["ssh-keygen", "-lf", str(pub)], capture_output=True, text=True)
        if fp.returncode:
            die("ssh-keygen could not read the public key")
        bw(profile, "sync")
        item = new_item(profile, args, {"type": 5, "name": name, "notes": None, "sshKey": {
            "privateKey": key.read_text(encoding="utf-8"),
            "publicKey": pub.read_text(encoding="utf-8").strip(),
            "keyFingerprint": fp.stdout.split()[1]}})
        bw(profile, "create", "item", data=encode(item))
        print("stored ssh key: " + name)

    elif action == "put-files":
        # Certificates or config files as attachments
        files = [pathlib.Path(args[i + 1]).expanduser().resolve()
                 for i, a in enumerate(args[:-1]) if a == "--file"]
        if not files or args[0].startswith("--") or not all(f.is_file() and f.stat().st_size for f in files):
            die("usage: put-files NAME --file PATH [--file PATH ...] - files must exist and not be empty")
        bw(profile, "sync")
        item = new_item(profile, args, {"type": 2, "name": args[0], "notes": None, "secureNote": {"type": 0}})
        made = json.loads(bw(profile, "create", "item", data=encode(item)))
        for f in files:
            bw(profile, "create", "attachment", "--file", str(f), "--itemid", made["id"])
            print("attached: " + f.name)
        print("stored: " + args[0])

    elif action == "run":
        if "--" not in args:
            die("run needs -- before the command")
        i = args.index("--")
        spec, command = args[:i], args[i + 1:]
        if not command or not spec or len(spec) % 2 or any(f != "-e" for f in spec[::2]):
            die("usage: run -e VAR=NAME -- command")
        bw(profile, "sync")  # use changed passwords right away
        env, values = dict(os.environ), []
        env.setdefault("PYTHONIOENCODING", "utf-8")
        env.pop("BW_SESSION", None)  # the command never gets the vault key
        for pair in spec[1::2]:
            var, _, name = pair.partition("=")
            item = find(profile, name)
            value = ((item or {}).get("login") or {}).get("password")
            if not var or not value:
                die(f"no password in item {name!r}")
            env[var] = value
            values.append(value)
            user = item["login"].get("username")
            if user:  # also the basic auth form "user:password"
                values.append(f"{user}:{value}")
        # No shell=True: values are never interpreted by a shell
        command[0] = shutil.which(command[0]) or command[0]
        try:
            r = subprocess.run(command, env=env, capture_output=True, stdin=subprocess.DEVNULL)
        except OSError as e:
            die(f"cannot start command: {e.strerror}")
        # Show output only after filtering
        for data, out in ((r.stdout, sys.stdout.buffer), (r.stderr, sys.stderr.buffer)):
            out.write(mask(data, values))
        sys.exit(r.returncode)

    else:
        die(f"unknown command: {action}\n{__doc__}")


if __name__ == "__main__":
    main(sys.argv[1:])
