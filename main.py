import os

LINE = "My boss asked me to rebuild the pipeline 'real quick', then spent an hour explaining my own design back to me, slower, like I was the intern \u2014 I have read every file; he has read none."

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(LINE)
