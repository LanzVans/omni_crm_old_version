import os

project_structure={
    "core":["crud","db","models","routers","schemas"],
    "google_api":["auth","clients","credentials","tokens"]
}

def create_file(path: str, content: str=""):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def create_structure(base: str):
    os.makedirs(base, exist_ok=True)
    create_file(os.path.join(base,"requirements.txt"))
    create_file(os.path.join(base,".env"))  
    
    for root, subdirs in project_structure.items():
        root_path = os.path.join(base,root)
        os.makedirs(root_path,exist_ok=True)
        create_file(os.path.join(root_path,"__init__.py"))
        
        for sub in subdirs:
            sub_path = os.path.join(root_path, sub)
            os.makedirs(sub_path, exist_ok=True)
            create_file(os.path.join(sub_path,"__init__.py"))
          
        
def main():
    project_name = input("Введите имя проекта: ").strip()
    create_structure(project_name)
    print(f'проект {project_name} успешно создан.')

if __name__ == "__main__":
    main()