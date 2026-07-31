# AI_NOTES

## AI Tool Used

I used ChatGPT as a development assistant while building this project. I used it to discuss the overall architecture, generate initial implementations for some components, explain errors, and review code during development.

## 1. AI-Generated vs. Self-Written Work

AI was primarily used to:

* Suggest the project structure.
* Generate initial versions of the FastAPI models, routes, storage layer, and unit tests.
* Help draft the README documentation.

I integrated the generated code into the project, adjusted it where necessary, connected the different modules, and ensured that all components worked together correctly.

## 2. Validation, Testing, and Changes

I did not use the generated code without verification. During development I:

* Fixed import and package issues so the project structure worked correctly.
* Resolved compatibility issues between Python 3.13 and Pydantic.
* Added and configured `pytest.ini` so the test suite executed correctly.
* Manually tested all API endpoints using FastAPI's Swagger UI.
* Ran the test suite repeatedly until all tests passed successfully.
* Verified that the API behaved correctly after each change.

## 3. AI Suggestions Not Used

I chose not to implement several suggestions because they were unnecessary for the assignment:

* Using a database instead of local JSON storage.
* Adding authentication or user management.
* Implementing Docker support.
* Adding additional features outside the assignment requirements.

These were intentionally omitted to keep the solution focused on the requested functionality.

## Summary

AI accelerated development by helping with code generation, debugging, and reviewing ideas. I validated the generated code, resolved implementation issues, tested the application manually and with automated tests, and made the final decisions on the implementation.
