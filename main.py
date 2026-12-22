# stdlib only grader entrypoint
import os
import sys

TEXT = "Crisp one egg directly onto a sizzling ring of crumbled feta until the bottom turns into a salty, golden crust cradling a runny golden yolk."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = ''.join([TEXT, '
'])
    
    # validate
    if not (1 <= len(content) <= 180 and content.strip()):
        raise ValueError("Invalid content")
        
    # write primary
    os.makedirs(out_dir, exist_ok=True)
    primary_path = os.path.join(out_dir, "entry.txt")
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # best-effort secondary
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(primary_path)
    print(len(content))

if __name__ == "__main__":
    main()
