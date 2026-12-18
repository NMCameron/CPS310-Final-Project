## 1. Project Summary

Which three features did you choose?

What does each feature do in your final project?

**Response:**
Favorite recipes, random recipes, and generate a grocery list. Favorite recipes allows the user to select a recipe from the list to add to their favorites. Random recipe selects a random recipe from the recipe list. Finally, generating a grocery list allows users to select recipes from the list to generate a grocery list for.
---

## 2. Feature Challenge

Which feature was the most difficult to implement?

What specifically made it challenging?

**Response:**
Generating the grocery list was a tad more difficult than I anticipated as it required more helper functions than I thought.
---

## 3. Git Workflow

Identify one branch and one pull request that best represent your development process.

What work happened there, and why did you separate that work from `main`?

**Response:**
feature/grocery-list best represents my workflow with Git, as I think it shows best practices. I implement the basic functionality first, and then establish tests in a later commit. But generally for all branches I tried to follow best practices with my GitHub workflow
---

## 4. Commit Quality

Identify one commit from your history that you think is especially good.

What makes it a useful commit?
**Response:**
`70afa86` I think represents best practice. While it isn't inherently useful, it outlines an innocuous change that changes the functionality entirely.
---

## 5. Testing Confidence

Which test gives you the most confidence in your project?

Why?

**Response:**
load_recipes_reads_json as the recipe list is a core functionality of this project, it is important that it is read in correctly.
---

## 6. Testing Curveball

Your entire test suite passes, but a user reports that one of your features is broken.

How could both things be true?

**Response:**
That feature either isn't being tested, or being tested with incorrect logic, creating a falsely passing test.
---

## 7. Regression

Describe one bug, mistake, or unintended behavior that your tests caught during development.

What test exposed it?

**Response:**
When testing the "save_grocery_list" functionality, the test was actually generating the files which was unintended. To fix this I had to go back and change the function for testing purposes.
---

## 8. Docker

What problem does your Docker setup solve that `requirements.txt` alone does not?

**Response:**
Docker gives a fresh environment running on the same python version as you. While `requirements.txt` checks dependencies, the version of the dependencies or python may vary.
---

## 9. Docker Curveball

Your project works correctly on your computer but fails inside Docker.

What are two things you would investigate first, and why?

**Response:**
First I would check that my requirements.txt is up to date and including each package I am using. Next I would check the Dockerfile and make sure it is set up correctly.
---

## 10. Continuous Integration

Explain what happens from the moment you push a commit to GitHub until your GitHub Actions workflow finishes.

**Response:**
When pushed to GitHub, it triggers the configured workflow, and a runner sets up the environment and executes automated tests and checks.
---

## 11. CI Curveball

What does a green CI result prove about your project?

What does it **not** prove?

**Response:**
Green results mean all automated checks, like tests, have passed. This doesn't mean that project is bug free.
---

## 12. AI-Assisted Development

Describe one AI suggestion you accepted or adapted during the project.

How did you verify that the suggestion was appropriate?

**Response:**
I needed a little help implementing the functions needed to export the grocery list, so I had AI help me plan. After a little tweaking, and reading through the agents changes, I accepted its changes. I also used AI to proofread and structure the `README.md`
---

## 13. AI Judgment

Describe one AI suggestion that you rejected, changed significantly, or would not trust without further verification.

Why?

**Response:**
I believe I was not specific enough with my prompts as when writing tests for creating the ingredients list, it wanted to rewrite large portions of its functionality, which I 
---

## 14. Security & Privacy

Identify one security or privacy risk you checked for in your project.

What did you do to reduce that risk?

**Response:**
I installed and ran Bandit to check for risks in my code, and the biggest risk it found was the assertions for testing, and using random. As random is pseudo-random it alerted me to this, however, I am not using it to encrypt anything, or for anything related to security so I disregarded this.
---

## 15. Professional Handoff

Imagine another developer clones your repository tomorrow and you are unavailable to help them.

What parts of your repository would help them understand, run, test, and continue the project?

**Response:**
Honestly the README has the most information about running, testing, and continuing the project.
---

## 16. Final Self-Assessment

What part of the project are you most proud of?

If you had one additional week, what would you improve first and why?

**Response:**
I was the most proud of adding the favorite list, as I really just had the most fun making it. It was simple but elegant changes that got it to where it is. If I had another week, I would probably make the favorites list persistent, and change how the grocery list works to outline which recipe the ingredients are for.