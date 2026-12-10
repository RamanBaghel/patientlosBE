Git workflow for each task
1. Create a new branch for the task, starting from an updated master.
   git checkout master                   # Switch to the local master branch
   git pull origin master                # Update local master with changes from remote master (GitHub)
   git checkout -b helio_new_task        # Create and switch to a new local branch based on local master

2. Make your changes to the code or notebooks.

3. Stage and commit your changes.
   git add .                             # Stage all non-ignored changes in the working directory
   git commit -m "Describe your changes" # Commit staged changes to the local helio_new_task branch

4. Push the branch to GitHub.
   git push origin helio_new_task        # Push local helio_new_task commits to remote helio_new_task on GitHub

5. Create a Pull Request (PR) on GitHub, propose merging the remote helio_new_task branch into the remote master branch.

6. Delete your local branch after pushing, as instructed by your teacher.
   git checkout master                   # Switch to the local master branch
   git branch -d helio_new_task          # Delete the local helio_new_task branch (remote branch on GitHub remains)

NOTE: If Git refuses because the branch is not fully merged, and you have verified that all commits are pushed:
   git branch -D helio_new_task             # Force-delete only the local branch; remote branch remains on GitHub

7. Start the next task by pulling the latest master and creating another branch.
   git pull origin master                # Update local master with the latest remote master changes
   git checkout -b helio_next_task       # Create and switch to a new local branch based on updated local master
