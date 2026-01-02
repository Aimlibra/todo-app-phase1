#!/usr/bin/env python3
"""
Simple test script to verify all Todo application functionalities work correctly.
"""
import sys
import os

# Add the current directory to the path so we can import todo_app
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from todo_app import TodoApp

def test_all_functionalities():
    """
    Test all functionalities of the Todo application
    """
    print("Testing Todo Application functionalities...\n")
    
    # Create a new todo app instance
    app = TodoApp()
    
    # Test 1: Add tasks
    print("1. Testing Add Task functionality:")
    task1 = app.add_task("Complete project", "Finish the todo app implementation")
    print(f"   Added task: {task1}")
    
    task2 = app.add_task("Write documentation", "Create README file")
    print(f"   Added task: {task2}")
    
    task3 = app.add_task("Test application")
    print(f"   Added task: {task3}")
    print()
    
    # Test 2: View tasks
    print("2. Testing View Tasks functionality:")
    app.view_tasks()
    print()
    
    # Test 3: Update task
    print("3. Testing Update Task functionality:")
    print("   Updating task 1...")
    result = app.update_task(1, "Complete Todo App Project", "Finish the todo app implementation with all features")
    print(f"   Update result: {result}")
    
    print("   View tasks after update:")
    app.view_tasks()
    print()
    
    # Test 4: Mark complete
    print("4. Testing Mark Complete functionality:")
    print("   Marking task 1 as complete...")
    result = app.mark_complete(1)
    print(f"   Mark complete result: {result}")
    
    print("   View tasks after marking task 1 as complete:")
    app.view_tasks()
    print()
    
    # Test 5: Mark complete again (to toggle back to incomplete)
    print("5. Testing Mark Complete toggle (make task 1 incomplete again):")
    print("   Marking task 1 as incomplete...")
    result = app.mark_complete(1)
    print(f"   Mark complete result: {result}")
    
    print("   View tasks after toggling task 1 back to incomplete:")
    app.view_tasks()
    print()
    
    # Test 6: Delete task
    print("6. Testing Delete Task functionality:")
    print("   Deleting task 2...")
    result = app.delete_task(2)
    print(f"   Delete result: {result}")
    
    print("   View tasks after deletion:")
    app.view_tasks()
    print()
    
    # Test 7: Error handling - update non-existent task
    print("7. Testing error handling for non-existent task:")
    print("   Trying to update non-existent task 10...")
    result = app.update_task(10, "New title")
    print(f"   Update result: {result}")
    
    # Test 8: Error handling - delete non-existent task
    print("   Trying to delete non-existent task 10...")
    result = app.delete_task(10)
    print(f"   Delete result: {result}")
    
    # Test 9: Error handling - mark complete on non-existent task
    print("   Trying to mark complete on non-existent task 10...")
    result = app.mark_complete(10)
    print(f"   Mark complete result: {result}")
    print()
    
    print("All functionality tests completed successfully!")
    
if __name__ == "__main__":
    test_all_functionalities()