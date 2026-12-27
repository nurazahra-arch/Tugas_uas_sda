from datetime import datetime
import re


class FolderNode:
    def __init__(self, folder_name: str, folder_path: str, parent=None):
        self.folder_name = folder_name
        self.folder_path = folder_path
        self.created_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.parent = parent
        self.sub_folders = []

    def is_root(self) -> bool:
        return self.parent is None

    def is_leaf(self) -> bool:
        return len(self.sub_folders) == 0


class DigitalFolderSystem:
    def __init__(self):
        self.root = None

    @staticmethod
    def is_valid_name(name: str) -> bool:
        if not name or not name.strip():
            return False
        return bool(re.match(r"^[^/\\:*?\"<>|]+$", name.strip()))

    def create_root(self, root_name: str) -> bool:
        if not self.is_valid_name(root_name):
            return False
        clean_name = root_name.strip()
        self.root = FolderNode(clean_name, f"/{clean_name}", parent=None)
        return True

    def search_folder(self, target: str, current=None):
        if current is None:
            current = self.root
        if current is None:
            return None

        if current.folder_name == target or current.folder_path == target:
            return current

        for child in current.sub_folders:
            found = self.search_folder(target, child)
            if found is not None:
                return found
        return None

    def insert_subfolder(self, parent_name: str, sub_name: str) -> tuple[bool, str]:
        if self.root is None:
            return False, "Root folder belum diinisialisasi."
        if not self.is_valid_name(sub_name):
            return False, "Nama sub-folder tidak valid."

        parent_node = self.search_folder(parent_name)
        if parent_node is None:
            return False, f"Folder induk '{parent_name}' tidak ditemukan."

        clean_sub = sub_name.strip()
        if any(child.folder_name == clean_sub for child in parent_node.sub_folders):
            return False, f"Sub-folder '{clean_sub}' sudah ada di dalam '{parent_node.folder_name}'."

        new_path = f"{parent_node.folder_path}/{clean_sub}"
        new_node = FolderNode(clean_sub, new_path, parent=parent_node)
        parent_node.sub_folders.append(new_node)
        return True, f"Sub-folder '{clean_sub}' berhasil ditambahkan."

    def display_hierarchy(self, node=None, level: int = 0):
        if self.root is None:
            print("Struktur folder belum dibuat.")
            return
        if node is None:
            node = self.root

        role = "Root" if node.is_root() else ("Leaf" if node.is_leaf() else "Parent/Child")
        indent = "  " * level
        connector = "" if level == 0 else "|-- "
        print(f"{indent}{connector}{node.folder_name} [{role}] ({node.folder_path})")

        for child in node.sub_folders:
            self.display_hierarchy(child, level + 1)

    def traversal_preorder(self, node=None, result=None):
        if result is None:
            result = []
        if node is None:
            node = self.root
        if node is None:
            return result

        result.append(node.folder_name)
        for child in node.sub_folders:
            self.traversal_preorder(child, result)
        return result

    def traversal_inorder(self, node=None, result=None):
        if result is None:
            result = []
        if node is None:
            node = self.root
        if node is None:
            return result

        if not node.sub_folders:
            result.append(node.folder_name)
            return result

        self.traversal_inorder(node.sub_folders[0], result)
        result.append(node.folder_name)
        for child in node.sub_folders[1:]:
            self.traversal_inorder(child, result)
        return result

    def traversal_postorder(self, node=None, result=None):
        if result is None:
            result = []
        if node is None:
            node = self.root
        if node is None:
            return result

        for child in node.sub_folders:
            self.traversal_postorder(child, result)
        result.append(node.folder_name)
        return result


if __name__ == "__main__":
    fs = DigitalFolderSystem()
    fs.create_root("Dokumen")
    fs.insert_subfolder("Dokumen", "Akademik")
    fs.insert_subfolder("Dokumen", "Penelitian")
    fs.insert_subfolder("Dokumen", "Administrasi")
    fs.insert_subfolder("Dokumen", "Pribadi")
    fs.insert_subfolder("Akademik", "Tugas")
    fs.insert_subfolder("Akademik", "Materi")

    print("=== HIERARKI FOLDER ===")
    fs.display_hierarchy()

    print("\n=== TRAVERSAL ===")
    print("Preorder :", fs.traversal_preorder())
    print("Inorder  :", fs.traversal_inorder())
    print("Postorder:", fs.traversal_postorder())

    target = fs.search_folder("Tugas")
    if target:
        print(f"\nDitemukan '{target.folder_name}' | Parent: {target.parent.folder_name} | Leaf: {target.is_leaf()}")
