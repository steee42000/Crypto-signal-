# This file will contain the core logic of the AGI.

class Agent:
    def __init__(self, tasks_file):
        self.tasks_file = tasks_file
        self.tasks = []

    def read_tasks(self):
        """Reads tasks from the tasks file."""
        try:
            with open(self.tasks_file, 'r') as f:
                self.tasks = [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            print(f"Error: The file {self.tasks_file} was not found.")
            self.tasks = []

import os

if __name__ == '__main__':
    # Build the path to the tasks file relative to this script's location.
    # __file__ is the path to the current script.
    # os.path.dirname(__file__) is the directory of the current script (src).
    # os.path.join(..., '..', 'tasks', 'divine_tasks.txt') goes up one level and then into tasks.
    script_dir = os.path.dirname(__file__)
    tasks_file_path = os.path.join(script_dir, '..', 'tasks', 'divine_tasks.txt')
    # os.path.abspath resolves the path to an absolute path.
    tasks_file_path = os.path.abspath(tasks_file_path)

    agent = Agent(tasks_file_path)
    agent.read_tasks()
    print("Tasks loaded:")
    for task in agent.tasks:
        print(f"- {task}")
