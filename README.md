# Simple Search Project

This project is a simple search application.

## Setup

1.  **Python Version**: Ensure you have Python 3.12 installed. You can check this with `python --version`.
2.  **Install Dependencies**: This project uses `uv` for dependency management.
    If you don't have `uv` installed, you can install it via `pip install uv`.
    Then, install the project dependencies:
    ```bash
    uv sync
    ```
3.  **Environment Variables**: This project requires a `TAVILY_API_KEY` for the search functionality. Create a `.env` file in the root directory of the project and add your API key:
    ```
    TAVILY_API_KEY="your_tavily_api_key_here"
    ```

## Usage

The `agent_utils.py` file contains a utility function `get_search_results` that leverages `pydantic_ai` and `tavily_search_tool` to perform searches.

```python
from agent_utils import get_search_results

query = "What is the capital of France?"
results = get_search_results(query)
print(results)
```

Since `streamlit` is a dependency, it is likely that there is a Streamlit application that utilizes this search functionality. To run a Streamlit application (if one exists, e.g., `app.py`):

```bash
streamlit run app.py
```
