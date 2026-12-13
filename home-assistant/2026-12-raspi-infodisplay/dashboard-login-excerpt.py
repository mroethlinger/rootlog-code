# Excerpt, not runnable on its own: login via the HA "trusted_networks" provider.
# request(), HA, CLIENT, Handler and the imports belong to your own server script.
def login():
    flow = request(HA + "/auth/login_flow", {"client_id": CLIENT,
                   "handler": ["trusted_networks", None], "redirect_uri": CLIENT})
    if flow["type"] == "form":
        user = next(iter(flow["data_schema"][0]["options"]))
        user = user[0] if isinstance(user, list) else user
        flow = request(HA + "/auth/login_flow/" + flow["flow_id"],
                       {"client_id": CLIENT, "user": user})
    tok = request(HA + "/auth/token", {"grant_type": "authorization_code",
                  "code": flow["result"], "client_id": CLIENT}, form=True)
    token.update(value=tok["access_token"], refresh=tok["refresh_token"],
                 expires=time.time() + tok["expires_in"] - 120)

# The page only needs two paths: "/" (index.html) and "/data.json".
# Listen locally only, the browser runs on the same machine:
ThreadingHTTPServer(("127.0.0.1", 8080), Handler).serve_forever()
