# Example prompts (the good versions)

## Code prompt with environment and safety net

```text
Windows 11, PowerShell 7. I am a beginner.
Input: the folder C:\Test\Fotos with JPG files.
Output: Each file is moved into a Year-Month subfolder,
based on the file's modification date.
Existing files must never be overwritten.
Build in a test run that only shows what would happen.
Explain each section in one sentence.
```

## Reporting an error

```text
I started the script with the test folder.
Expected: a list of planned moves.
Happened: this error message: [insert complete message]
Here are the lines affected: [insert lines]
Explain the cause and show only the changed lines.
```

## Task for an agent tool

```text
In the file import.py, reading breaks down with empty lines.
Only change this file. Empty lines should be skipped.
Run the existing tests afterwards and tell me the result.
```
