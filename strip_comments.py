import re

def clean_html():
    path = "e:/Downloads/WS/Portfolio/index.html"
    with open(path, "r", encoding="utf-8") as f:
        html = f.read()
    
    # Remove HTML comments
    html = re.sub(r'<!--(.*?)-->', '', html, flags=re.DOTALL)
    
    # Remove CSS/JS /* ... */ blocks
    html = re.sub(r'/\*(.*?)\*/', '', html, flags=re.DOTALL)
    
    # Remove JS // comments safely (ensure not to strip URLs)
    lines = html.splitlines()
    out = []
    for line in lines:
        if '//' in line and 'http' not in line:
            line = line.split('//')[0]
            if not line.strip():
                continue
        if line.strip() == '' and out and out[-1].strip() == '':
            continue # simple consecutive blank line reducer
        out.append(line)
        
    with open(path, "w", encoding="utf-8") as f:
        f.write('\n'.join(out))

def clean_css():
    path = "e:/Downloads/WS/Portfolio/styles.css"
    with open(path, "r", encoding="utf-8") as f:
        css = f.read()
    
    css = re.sub(r'/\*(.*?)\*/', '', css, flags=re.DOTALL)
    
    lines = css.splitlines()
    out = []
    for line in lines:
        if line.strip() == '' and out and out[-1].strip() == '':
            continue
        out.append(line)
        
    with open(path, "w", encoding="utf-8") as f:
        f.write('\n'.join(out))

clean_html()
clean_css()
