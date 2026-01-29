"""
Comprehensive Test Suite for Dev Agent
Tests all major functionality including intent classification, argument extraction, and tool execution
"""

import unittest
import os
import tempfile
import shutil
from unittest.mock import Mock, patch, MagicMock

# We'll need to organize the imports based on actual structure
# Add parent directory to path
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from routing.intent_classifier import IntentClassifier
from routing.argument_extractor import ArgumentExtractor
from core.conversation_state import ConversationState


class TestIntentClassifier(unittest.TestCase):
    """Test intent classification functionality"""
    
    def setUp(self):
        self.classifier = IntentClassifier()
    
    def test_file_creation_intent(self):
        """Test file creation intent detection"""
        self.assertEqual(
            self.classifier.classify("create a file called test.py"),
            "create_file"
        )
        self.assertEqual(
            self.classifier.classify("create file main.py"),
            "create_file"
        )
    
    def test_folder_creation_intent(self):
        """Test folder creation intent detection"""
        self.assertEqual(
            self.classifier.classify("create a folder called project"),
            "create_folder"
        )
        self.assertEqual(
            self.classifier.classify("create folder new_project"),
            "create_folder"
        )
    
    def test_open_file_intent(self):
        """Test open file intent detection"""
        self.assertEqual(
            self.classifier.classify("open file test.py"),
            "open_file"
        )
        self.assertEqual(
            self.classifier.classify("open main.py"),
            "open_file"
        )
    
    def test_delete_intent(self):
        """Test delete intent detection"""
        self.assertEqual(
            self.classifier.classify("delete file test.txt"),
            "delete_path"
        )
        self.assertEqual(
            self.classifier.classify("remove folder old_project"),
            "delete_path"
        )
    
    def test_rename_intent(self):
        """Test rename intent detection"""
        self.assertEqual(
            self.classifier.classify("rename old.py to new.py"),
            "rename_file"
        )
    
    def test_dead_code_intent(self):
        """Test dead code detection intent"""
        self.assertEqual(
            self.classifier.classify("find dead code"),
            "dead_code_detector"
        )
        self.assertEqual(
            self.classifier.classify("detect dead code in test.py"),
            "dead_code_in_file"
        )
    
    def test_llm_summarize_intent(self):
        """Test LLM code summarization intent"""
        self.assertEqual(
            self.classifier.classify("explain main.py"),
            "llm_summarize_code"
        )
        self.assertEqual(
            self.classifier.classify("summarize code.py"),
            "llm_summarize_code"
        )
        # Test with just a path
        self.assertEqual(
            self.classifier.classify("/path/to/file.py"),
            "llm_summarize_code"
        )
    
    def test_search_intents(self):
        """Test file search intents"""
        self.assertEqual(
            self.classifier.classify("find files named test"),
            "search_files_by_name"
        )
        self.assertEqual(
            self.classifier.classify("search for files containing hello"),
            "search_files_by_content"
        )
        self.assertEqual(
            self.classifier.classify("find .py files"),
            "search_files_by_extension"
        )
    
    def test_web_intents(self):
        """Test web-related intents"""
        self.assertEqual(
            self.classifier.classify("search web for python tutorials"),
            "open_web_search"
        )
        self.assertEqual(
            self.classifier.classify("fetch url https://example.com"),
            "fetch_url"
        )
    
    def test_git_intents(self):
        """Test git-related intents"""
        self.assertEqual(
            self.classifier.classify("git status"),
            "git_status"
        )
        self.assertEqual(
            self.classifier.classify("show last commits"),
            "git_last_commits"
        )
    
    def test_virtualenv_intent(self):
        """Test virtual environment creation intent"""
        self.assertEqual(
            self.classifier.classify("create virtualenv in myproject"),
            "create_virtualenv"
        )
        self.assertEqual(
            self.classifier.classify("create venv in project"),
            "create_virtualenv"
        )
    
    def test_install_packages_intent(self):
        """Test package installation intent"""
        self.assertEqual(
            self.classifier.classify("install requests"),
            "install_packages"
        )
        self.assertEqual(
            self.classifier.classify("pip install fastapi"),
            "install_packages"
        )
    
    def test_greeting_intent(self):
        """Test greeting detection"""
        self.assertEqual(
            self.classifier.classify("hello"),
            "greeting"
        )
        self.assertEqual(
            self.classifier.classify("hi"),
            "greeting"
        )


class TestArgumentExtractor(unittest.TestCase):
    """Test argument extraction from user input"""
    
    def setUp(self):
        self.extractor = ArgumentExtractor()
    
    def test_create_file_extraction(self):
        """Test file creation argument extraction"""
        args = self.extractor.extract("create_file", "create test.py on desktop")
        self.assertEqual(args.get("filename"), "test.py")
        self.assertEqual(args.get("directory"), "desktop")
    
    def test_open_file_extraction(self):
        """Test open file argument extraction"""
        args = self.extractor.extract("open_file", "open main.py")
        self.assertEqual(args.get("filename"), "main.py")
    
    def test_delete_extraction(self):
        """Test delete argument extraction"""
        args = self.extractor.extract("delete_path", "delete file old.txt")
        self.assertEqual(args.get("name"), "old.txt")
    
    def test_rename_extraction(self):
        """Test rename argument extraction"""
        args = self.extractor.extract("rename_file", "rename old.py to new.py")
        self.assertEqual(args.get("old_name"), "old.py")
        self.assertEqual(args.get("new_name"), "new.py")
    
    def test_llm_summarize_extraction(self):
        """Test LLM summarize argument extraction"""
        # Test with quoted path
        args = self.extractor.extract("llm_summarize_code", 'explain "/path/to/file.py"')
        self.assertEqual(args.get("file_path"), "/path/to/file.py")
        
        # Test with unquoted path
        args = self.extractor.extract("llm_summarize_code", "explain main.py")
        self.assertEqual(args.get("file_path"), "main.py")
        
        # Test with function name
        args = self.extractor.extract("llm_summarize_code", "explain function my_func in test.py")
        self.assertEqual(args.get("function_name"), "my_func")
        
        # Test style extraction
        args = self.extractor.extract("llm_summarize_code", "explain detailed test.py")
        self.assertEqual(args.get("style"), "detailed")
    
    def test_dead_code_extraction(self):
        """Test dead code file path extraction"""
        args = self.extractor.extract("dead_code_in_file", "find dead code in main.py")
        self.assertEqual(args.get("file_path"), "main.py")
    
    def test_search_extraction(self):
        """Test search argument extraction"""
        args = self.extractor.extract("search_files_by_name", "find files named test")
        self.assertEqual(args.get("keyword"), "test")
        
        args = self.extractor.extract("search_files_by_extension", "find .py files")
        self.assertEqual(args.get("extension"), ".py")
        
        args = self.extractor.extract("search_files_by_content", "search for keyword inside files")
        self.assertIn("keyword", args.get("keyword", ""))
    
    def test_install_packages_extraction(self):
        """Test package installation argument extraction"""
        args = self.extractor.extract("install_packages", "install requests fastapi in myproject")
        self.assertIn("requests", args.get("packages", []))
        self.assertIn("fastapi", args.get("packages", []))
        self.assertEqual(args.get("project_path"), "myproject")
    
    def test_virtualenv_extraction(self):
        """Test virtual environment creation argument extraction"""
        args = self.extractor.extract("create_virtualenv", "create venv in myproject")
        self.assertEqual(args.get("project_path"), "myproject")
    
    def test_web_search_extraction(self):
        """Test web search argument extraction"""
        args = self.extractor.extract("open_web_search", "search web for python tutorials")
        self.assertIn("python", args.get("query", "").lower())


class TestConversationState(unittest.TestCase):
    """Test conversation state management"""
    
    def setUp(self):
        self.state = ConversationState()
    
    def test_initial_state(self):
        """Test initial state values"""
        self.assertIsNone(self.state.active_intent)
        self.assertEqual(self.state.collected_args, {})
        self.assertEqual(self.state.pending_slots, [])
        self.assertFalse(self.state.awaiting_confirmation)
        self.assertFalse(self.state.awaiting_disambiguation)
    
    def test_state_reset(self):
        """Test state reset functionality"""
        self.state.active_intent = "create_file"
        self.state.collected_args = {"test": "value"}
        self.state.pending_slots = ["slot1"]
        self.state.awaiting_confirmation = True
        
        self.state.reset()
        
        self.assertIsNone(self.state.active_intent)
        self.assertEqual(self.state.collected_args, {})
        self.assertEqual(self.state.pending_slots, [])
        self.assertFalse(self.state.awaiting_confirmation)
    
    def test_slot_filling(self):
        """Test slot filling workflow"""
        self.state.active_intent = "create_file"
        self.state.pending_slots = ["directory", "filename"]
        self.state.collected_args = {}
        
        # Fill first slot
        self.state.pending_slots.pop(0)
        self.state.collected_args["directory"] = "desktop"
        
        self.assertEqual(len(self.state.pending_slots), 1)
        self.assertEqual(self.state.collected_args["directory"], "desktop")


class TestFileSystemOperations(unittest.TestCase):
    """Test file system operations"""
    
    def setUp(self):
        """Create temporary directory for testing"""
        self.test_dir = tempfile.mkdtemp()
        self.original_dir = os.getcwd()
        os.chdir(self.test_dir)
    
    def tearDown(self):
        """Clean up temporary directory"""
        os.chdir(self.original_dir)
        shutil.rmtree(self.test_dir)
    
    def test_create_file(self):
        """Test file creation"""
        from tools.fs import create_file
        
        test_file = os.path.join(self.test_dir, "test.txt")
        result = create_file(test_file, "test content")
        
        self.assertTrue(os.path.exists(test_file))
        with open(test_file, 'r') as f:
            self.assertEqual(f.read(), "test content")
    
    def test_create_folder(self):
        """Test folder creation"""
        from tools.fs import create_folder
        
        test_folder = os.path.join(self.test_dir, "test_folder")
        result = create_folder(test_folder)
        
        self.assertTrue(os.path.isdir(test_folder))
    
    def test_rename_file(self):
        """Test file renaming"""
        from tools.fs import rename_file
        
        old_path = os.path.join(self.test_dir, "old.txt")
        new_path = os.path.join(self.test_dir, "new.txt")
        
        # Create initial file
        with open(old_path, 'w') as f:
            f.write("test")
        
        result = rename_file(old_path, new_path)
        
        self.assertFalse(os.path.exists(old_path))
        self.assertTrue(os.path.exists(new_path))
    
    def test_delete_file(self):
        """Test file deletion"""
        from tools.fs import delete_path
        
        test_file = os.path.join(self.test_dir, "delete_me.txt")
        
        # Create file
        with open(test_file, 'w') as f:
            f.write("test")
        self.assertTrue(os.path.exists(test_file))
        
        result = delete_path(test_file)
        
        self.assertFalse(os.path.exists(test_file))
    
    def test_preview_file(self):
        """Test file preview"""
        from tools.fs import preview_file
        test_file = os.path.join(self.test_dir, "preview.txt")
        
        # Create file with multiple lines
        content = "\n".join([f"Line {i}" for i in range(30)])
        with open(test_file, 'w') as f:
            f.write(content)
        
        preview = preview_file(test_file, lines=5)
        
        self.assertIn("Line 0", preview)
        self.assertIn("Line 4", preview)
        self.assertNotIn("Line 25", preview)


class TestSearchOperations(unittest.TestCase):
    """Test search operations"""
    
    def setUp(self):
        """Create temporary directory with test files"""
        self.test_dir = tempfile.mkdtemp()
        self.original_dir = os.getcwd()
        
        # Create test files
        open(os.path.join(self.test_dir, "test.py"), 'w').write("def hello(): pass")
        open(os.path.join(self.test_dir, "main.py"), 'w').write("import sys")
        open(os.path.join(self.test_dir, "readme.txt"), 'w').write("readme content")
        open(os.path.join(self.test_dir, "data.json"), 'w').write('{"key": "value"}')
    
    def tearDown(self):
        """Clean up"""
        os.chdir(self.original_dir)
        shutil.rmtree(self.test_dir)
    
    def test_search_by_name(self):
        """Test search by filename"""
        from tools.search import search_files_by_name
        
        results = search_files_by_name("test", root=self.test_dir)
        
        self.assertTrue(any("test.py" in r for r in results))
    
    def test_search_by_extension(self):
        """Test search by file extension"""
        from tools.search import search_files_by_extension
        
        results = search_files_by_extension(".py", root=self.test_dir)
        
        self.assertEqual(len(results), 2)
        self.assertTrue(all(r.endswith(".py") for r in results))
    
    def test_search_by_content(self):
        """Test search by file content"""
        from tools.search import search_files_by_content
        
        results = search_files_by_content("import", root=self.test_dir)
        
        self.assertTrue(any("main.py" in r for r in results))
    
    def test_list_recent_files(self):
        """Test listing recent files"""
        from tools.search import list_recent_files
        
        results = list_recent_files(root=self.test_dir, limit=5)
        
        self.assertLessEqual(len(results), 5)
        self.assertGreater(len(results), 0)


class TestCodeAnalysis(unittest.TestCase):
    """Test code analysis features"""
    
    def setUp(self):
        """Create temporary directory with test Python files"""
        self.test_dir = tempfile.mkdtemp()
    
    def tearDown(self):
        """Clean up"""
        shutil.rmtree(self.test_dir)
    
    def test_dead_code_detection(self):
        """Test dead code detection in a file"""
        from tools.code_analysis import dead_code_in_file
        
        # Create test file with dead code
        test_file = os.path.join(self.test_dir, "test.py")
        with open(test_file, 'w') as f:
            f.write("""
def used_function():
    return "used"

def unused_function():
    return "unused"

def another_unused():
    pass

# Call only used_function
result = used_function()
""")
        
        dead_funcs = dead_code_in_file(test_file)
        
        self.assertIn("unused_function", dead_funcs)
        self.assertIn("another_unused", dead_funcs)
        self.assertNotIn("used_function", dead_funcs)
    
    def test_code_intent_search(self):
        """Test code intent search"""
        from tools.code_analysis import code_intent_search
        
        # Create test files
        test_file = os.path.join(self.test_dir, "database.py")
        with open(test_file, 'w') as f:
            f.write("def connect_database(): pass")
        
        results = code_intent_search("database", root=self.test_dir)
        
        self.assertTrue(any("database.py" in r for r in results))


class TestIntegration(unittest.TestCase):
    """Integration tests for the full agent workflow"""
    
    def setUp(self):
        """Set up integration test environment"""
        self.test_dir = tempfile.mkdtemp()
        self.original_dir = os.getcwd()
    
    def tearDown(self):
        """Clean up"""
        os.chdir(self.original_dir)
        shutil.rmtree(self.test_dir)
    
    def test_full_workflow_create_file(self):
        """Test complete workflow for creating a file"""
        classifier = IntentClassifier()
        extractor = ArgumentExtractor()
        
        user_input = "create test.py on desktop"
        
        # Step 1: Classify intent
        intent = classifier.classify(user_input)
        self.assertEqual(intent, "create_file")
        
        # Step 2: Extract arguments
        args = extractor.extract(intent, user_input)
        self.assertEqual(args.get("filename"), "test.py")
        self.assertEqual(args.get("directory"), "desktop")
    
    def test_full_workflow_search(self):
        """Test complete workflow for file search"""
        classifier = IntentClassifier()
        extractor = ArgumentExtractor()
        
        user_input = "find files named test"
        
        # Step 1: Classify intent
        intent = classifier.classify(user_input)
        self.assertEqual(intent, "search_files_by_name")
        
        # Step 2: Extract arguments
        args = extractor.extract(intent, user_input)
        self.assertEqual(args.get("keyword"), "test")


def run_tests():
    """Run all tests and generate report"""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestIntentClassifier))
    suite.addTests(loader.loadTestsFromTestCase(TestArgumentExtractor))
    suite.addTests(loader.loadTestsFromTestCase(TestConversationState))
    suite.addTests(loader.loadTestsFromTestCase(TestFileSystemOperations))
    suite.addTests(loader.loadTestsFromTestCase(TestSearchOperations))
    suite.addTests(loader.loadTestsFromTestCase(TestCodeAnalysis))
    suite.addTests(loader.loadTestsFromTestCase(TestIntegration))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result


if __name__ == "__main__":
    print("=" * 70)
    print("Running Dev Agent Test Suite")
    print("=" * 70)
    result = run_tests()
    
    print("\n" + "=" * 70)
    print("Test Summary")
    print("=" * 70)
    print(f"Tests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print(f"Success rate: {((result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun * 100):.1f}%")
    
    if result.wasSuccessful():
        print("\n✅ All tests passed!")
    else:
        print("\n❌ Some tests failed. See details above.")
