#!/usr/bin/env python3
"""
Quick test script to verify deployment readiness
Run this before pushing to GitHub to catch any issues
"""

import sys
import os
import importlib.util

def test_imports():
    """Test if all required packages can be imported."""
    import_tests = [
        ('streamlit', 'streamlit'),
        ('langchain', 'langchain'), 
        ('langchain_google_genai', 'langchain_google_genai'),
        ('langchain_chroma', 'langchain_chroma'),
        ('chromadb', 'chromadb'),
        ('google-generativeai', 'google.generativeai'),
        ('pdfminer.six', 'pdfminer.high_level'),
        ('mysql-connector-python', 'mysql.connector'),
        ('python-dotenv', 'dotenv')
    ]
    
    print("🔍 Testing package imports...")
    failed_imports = []
    
    for package_name, import_name in import_tests:
        try:
            __import__(import_name)
            print(f"  ✅ {package_name}")
        except ImportError as e:
            print(f"  ❌ {package_name}: {e}")
            failed_imports.append(package_name)
    
    return len(failed_imports) == 0

def test_env_config():
    """Test environment configuration."""
    print("\n🔧 Testing environment configuration...")
    
    # Load environment
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.getenv("GOOGLE_API_KEY")
    if api_key and len(api_key) > 10:
        print(f"  ✅ GOOGLE_API_KEY found (length: {len(api_key)})")
    else:
        print("  ❌ GOOGLE_API_KEY missing or invalid")
        return False
    
    return True

def test_file_structure():
    """Test if all required files exist."""
    print("\n📁 Testing file structure...")
    
    required_files = [
        'app.py',
        'db.py', 
        'requirements.txt',
        'README.md',
        '.streamlit/config.toml',
        '.gitignore',
        'sample_transcript.txt'
    ]
    
    missing_files = []
    for file in required_files:
        if os.path.exists(file):
            print(f"  ✅ {file}")
        else:
            print(f"  ❌ {file} - MISSING")
            missing_files.append(file)
    
    return len(missing_files) == 0

def main():
    print("🚀 Meeting Intelligence Agent - Deployment Test\n")
    
    tests_passed = 0
    total_tests = 3
    
    # Run tests
    if test_imports():
        tests_passed += 1
    
    if test_env_config():
        tests_passed += 1
        
    if test_file_structure():
        tests_passed += 1
    
    # Summary
    print(f"\n📊 Test Results: {tests_passed}/{total_tests} passed")
    
    if tests_passed == total_tests:
        print("🎉 All tests passed! Ready for deployment.")
        print("\n🚀 Next steps:")
        print("1. Push to GitHub: git add . && git commit -m 'Deploy Meeting Agent' && git push")
        print("2. Go to share.streamlit.io and deploy your repo")
        print("3. Add your GOOGLE_API_KEY to Streamlit secrets")
        return True
    else:
        print("❌ Some tests failed. Please fix the issues above before deploying.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)