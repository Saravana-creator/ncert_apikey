import os

files_to_remove = [
    'debug_gemini.py',
    'deep_debug.py',
    'diagnose.py',
    'final_diagnostic.py',
    'gemini_diagnose.py',
    'list_all_models.py',
    'list_models.py',
    'quick_net_test.bat',
    'test_api_direct.py',
    'test_llm.py',
    'test_model_output.py',
    'test_system.py',
    'API_CHANGES_SUMMARY.md',
    'PROJECT_CATALOG.md',
    'model_list.txt',
    'model_list_all.txt',
    'model_list.txt'
]

cwd = os.getcwd()
print(f"Current working directory: {cwd}")

for file_name in files_to_remove:
    file_path = os.path.join(cwd, file_name)
    if os.path.exists(file_path):
        try:
            os.remove(file_path)
            print(f"Successfully deleted: {file_name}")
        except Exception as e:
            print(f"Error deleting {file_name}: {e}")
    else:
        print(f"File not found, skipping: {file_name}")

print("Cleanup script finished.")
