# Path Traversal Edge Cases (Stage 19)

## Vulnerability Description
The fix for the Stage 13 Path Traversal vulnerability used `os.path.realpath()` and a prefix check (`startswith(base_dir)`). This validation lacks a path separator. As a result, sibling directories starting with the base directory's name (e.g., `static_old` for `static`) bypass the check. The file `static_old/secret.txt` is considered valid because the string starts with `.../static`.

## Exploitation Steps
1. Created a local fixture: `mkdir static_old` and `echo "SECRET_KEY = '12345'" > static_old/secret.txt`. Added `static_old/` to `.gitignore`.
2. Navigated to: `http://127.0.0.1:5000/view-file?file=../static_old/secret.txt`
3. The server returned HTTP 200 and displayed the contents of `secret.txt`, proving file read outside the `static` root.

## Evidence

### Sibling-Prefix Bypass (Before Fix)
![Bypass](/static/screenshots/pt/01-sibling-bypass.png)

## Mitigation
The prefix check was updated to include the path separator in `app.py`:
```python
if not (filepath == base_dir or filepath.startswith(base_dir + os.sep)):
    return "Access Denied", 403
```

### Hardened Fix (After Fix)
![Hardened](/static/screenshots/pt/02-hardened-fix.png)