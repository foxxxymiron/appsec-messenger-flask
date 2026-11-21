# XML External Entity (XXE) (Stage 16)

## Vulnerability Description
The application contains an XML import functionality (`/xml-import`) that allows users to upload XML data. 

The vulnerable code used `lxml.etree.XMLParser` with `resolve_entities=True` and `load_dtd=True`. This configuration allowed the XML parser to process external entities defined in the `<!DOCTYPE>` declaration. An attacker could exploit this by defining an entity that points to a local file (e.g., `file:///C:/Windows/win.ini`), forcing the server to read the file and include its contents in the response.

## Exploitation Steps
1. Logged in to the messenger.
2. Intercepted the request to `/xml-import`.
3. Sent a POST request with a malicious XML payload containing an external entity:
   ```xml
   <?xml version="1.0" encoding="UTF-8"?>
   <!DOCTYPE user [ <!ENTITY xxe SYSTEM "file:///C:/Windows/win.ini"> ]>
   <user><name>&xxe;</name></user>
   ```
4. The server parsed the XML, resolved the external entity, read the `win.ini` file, and returned its contents in the response.

## Evidence

### Vulnerable Code
![Vulnerable Code](../static/screenshots/xxe/01-xxe-vuln-code.png)

### Exploit (Reading Local File)
![Exploit](../static/screenshots/xxe/02-xxe-exploit.png)

## Mitigation
To fix this vulnerability, the XML parser was configured to disable the processing of external entities and DTDs.
1. **Disable DTD and Entities:** The parser was updated with `load_dtd=False`, `resolve_entities=False`, and `no_network=True`.
2. **Safe XML Parsing:** This configuration ensures that the parser ignores external entities and does not read local files or make network requests.

### Fixed Code
```python
parser = etree.XMLParser(load_dtd=False, resolve_entities=False, no_network=True)
root = etree.fromstring(xml_data, parser=parser)
```

## Evidence (Defense)

### Fixed Code
![Fixed Code](../static/screenshots/xxe/03-xxe-fixed-code.png)

### Exploit Failed (Entity Ignored)
![Blocked](../static/screenshots/xxe/04-xxe-blocked.png)