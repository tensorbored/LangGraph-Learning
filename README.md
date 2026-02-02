LLM & LangGraph Learning Repository

A comprehensive learning and development repository exploring LLM applications, LangGraph workflows, LLMs memory systems, and Model Context Protocol (MCP) implementations.

All the files are using Open Source (Free) LLMs.

## Repository Structure

### 📚 [chatbot-in-langgraph/](chatbot-in-langgraph/)
Complete chatbot implementations using LangGraph with various features:
- **a_langgraph_backend.py** - Basic LangGraph chatbot backend
- **a_streamlit_frontend.py** - Simple Streamlit interface
- **b_streamlit_frontend_streaming.py** - Streaming responses
- **c_streamlit_frontend_threading.py** - Threading-based implementation
- **d_langgraph_database_backend.py** - Database integration backend
- **d_streamlit_frontend_database.py** - Database-connected frontend
- **e_langgraph_tool_backend.py** - Tool-integrated backend
- **e_streamlit_frontend_tool.py** - Tool-based frontend
- **f_langgraph_mcp_backend.py** - MCP (Model Context Protocol) backend
- **f_streamlit_frontend_mcp.py** - MCP-enabled frontend
- **g_langraph_rag_backend.py** - RAG (Retrieval Augmented Generation) backend
- **g_streamlit_rag_frontend.py** - RAG frontend

### 🎓 [langgraph-tutorials/](langgraph-tutorials/)
Educational notebooks and scripts exploring LangGraph concepts:
- **0_test_installation.ipynb** - Setup verification
- **1_bmi_workflow.ipynb** - BMI calculation workflow
- **2_simple_llm_workflow.ipynb** - Basic LLM integration
- **3_prompt_chaining.ipynb** - Chaining prompts
- **4_batsman_workflow.ipynb** - Complex workflow example
- **5_UPSC_essay_workflow.ipynb** - Essay generation workflow
- **6_quadratic_equation_workflow.ipynb** - Math problem solving
- **7_review_reply_workflow.ipynb** - Review generation workflow
- **8_X_post_generator.ipynb** - Social media content generation
- **9_basic_chatbot.ipynb** - Basic chatbot implementation
- **10_persistence.ipynb** - State persistence
- **11_tools.ipynb** - Tool integration
- **12_mcp.py** - MCP integration
- **13_rag.ipynb** - RAG implementation
- **14.1_hitl.ipynb** - Human-in-the-loop patterns
- **14.2_chatbot_without_hitl.py** - Standard chatbot
- **14.3_chatbot_with_hitl.py** - HITL-enabled chatbot
- **15.1_subgraphs.ipynb** - Subgraph patterns
- **15.2_subgraph_shared.ipynb** - Shared subgraph patterns

### 💼 [langsmith-masterclass/](langsmith-masterclass/)
LangSmith & LangChain advanced patterns:
- **1_simple_llm_call.py** - Basic LLM calls
- **2_sequential_chain.py** - Sequential chain patterns
- **3_rag_v1.py to 3_rag_v4.py** - RAG implementation versions
- **4_agent.py** - Agent patterns
- **5_langgraph.py** - LangGraph integration

### 🔌 [MCP/](MCP/)
Model Context Protocol implementations:
- **expense-tracker-mcp-server/** - Expense tracking MCP server
  - **categories.json** - Category definitions
  - **main.py** - Main server implementation
  - **manim-mcp-server/** - Manim animation MCP server
- **mcp-client/** - MCP client implementations
- **test-remote-server/** - Test MCP server setup

### 🧠 [memory-in-llms/](memory-in-llms/)
Exploring memory systems in LLMs:
- **1_stm.ipynb** - Short-term memory basics
- **2_stm_persistence.ipynb** - STM persistence
- **3_stm_trimming.ipynb** - STM trimming strategies
- **4_stm_deletion.ipynb** - STM deletion
- **5_stm_summarization.ipynb** - STM summarization
- **6_ltm_basics.ipynb** - Long-term memory basics
- **7_ltm_implementation.ipynb** - LTM implementation
- **8_ltm_postgres.ipynb** - PostgreSQL-backed LTM

## Project Setup

Each subdirectory contains its own `requirements.txt` file. Install dependencies for a specific project:

### Using pip
```bash
cd <project-directory>
pip install -r requirements.txt
```

### Using uv (recommended)
```bash
cd <project-directory>
uv sync
```

For global dependency installation with uv:
```bash
uv pip install -r requirements.txt
```

## Running Applications

### Streamlit Apps
```bash
cd chatbot-in-langgraph
streamlit run a_streamlit_frontend.py
```

### Jupyter Notebooks
```bash
cd langgraph-tutorials
jupyter notebook
```

### Python Scripts
```bash
python script_name.py
```

## Key Technologies

- **LangChain/LangSmith** - LLM application framework
- **LangGraph** - Workflow orchestration
- **Streamlit** - Web UI framework
- **Model Context Protocol (MCP)** - Tool integration protocol
- **PostgreSQL** - Database backend
- **Docker** - Containerization (docker-compose.yml available)

## Notes

- Each subdirectory is a self-contained project with its own requirements
- Some projects integrate with external APIs (ensure API keys are configured)
- Check individual project READMEs for specific setup instructions
