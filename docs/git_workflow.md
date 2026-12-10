This is the Git Workflow.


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

5. Create a Pull Request (PR) on GitHub, propose merging the remote helio_new_task branch into the remote master branch. Once complete, the PR will be open on GitHub, awaiting review and merging.
   5.1. Open your project repository on GitHub.
   5.2. Go to the Pull requests tab.
   5.3. Click New pull request.
   5.4 Set:
       - Base: master (destination branch).
       - Compare: helio_new_task (source branch).
   5.5. Check the changes shown in the comparison.
   5.6. Click Create pull request.
   5.7. Add a title and description explaining your changes.
   5.8. Click Create pull request to submit it. The PR is now open, awaiting review and merging.

6. Merge the Pull Request (when approved). Once complete, your changes are integrated into the remote master branch.
   6.1. Open the PR.
   6.2. Review the final changes and approval status.
   6.3. Click Merge pull request.
   6.4. Confirm the merge.
   6.5. Click Delete branch on GitHub (optional but recommended).

7. Delete your local branch after pushing, as instructed by your teacher.
   git checkout master                   # Switch to the local master branch
   git pull origin master                # Update local master with the merged changes from remote master
   git branch -d helio_new_task          # Delete the local helio_new_task branch (remote branch on GitHub remains)

   NOTE: If Git refuses because the branch is not fully merged, and you have verified that all commits are pushed:
   git branch -D helio_new_task          # Force-delete only the local branch; remote branch remains on GitHub

8. Start the next task by pulling the latest master and creating another branch.
   git pull origin master                # Update local master with the latest remote master changes
   git checkout -b helio_next_task       # Create and switch to a new local branch based on updated local master
