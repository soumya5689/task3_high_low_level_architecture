# architecture/pipeline.py

from .requirement_parser import extract_modules


def describe_module(name: str) -> str:
    name_low = name.lower()
    if "auth" in name_low or "login" in name_low:
        return f"{name}: Handles user registration, login, logout, and session management."
    if "payment" in name_low:
        return f"{name}: Integrates with payment gateways, handles orders, and transaction records."
    if "document" in name_low or "parsing" in name_low or "pdf" in name_low:
        return f"{name}: Accepts file uploads, extracts raw text (page-wise), and normalizes content."
    if "chat" in name_low or "ai" in name_low:
        return f"{name}: Takes user queries, retrieves relevant data, and generates responses."
    if "video" in name_low:
        return f"{name}: Processes, stores, and retrieves video clips or summaries."
    return f"{name}: Core business logic module for the main features of the system."


def generate_architecture(requirement: str):
    modules = extract_modules(requirement)

    # 1) MODULES BREAKDOWN
    modules_section_lines = ["### 1. MODULES BREAKDOWN"]
    for m in modules:
        modules_section_lines.append(f"- {describe_module(m)}")
    modules_section = "\n".join(modules_section_lines)

    # 2) DATABASE SCHEMA
    db_section = f"""### 2. DATABASE SCHEMA

Suggested tables:

1. **users**
   - id (PK, int)
   - email (unique, string)
   - password_hash (string)
   - created_at (datetime)

2. **documents**
   - id (PK, int)
   - user_id (FK → users.id)
   - filename (string)
   - original_path (string)
   - created_at (datetime)
   - status (enum: uploaded, processed)

3. **pages**
   - id (PK, int)
   - document_id (FK → documents.id)
   - page_number (int)
   - raw_text (text)
   - created_at (datetime)

4. **logs**
   - id (PK, int)
   - user_id (FK → users.id, nullable)
   - action (string)
   - metadata (json)
   - created_at (datetime)
"""

    # 3) API ENDPOINTS
    api_section = """### 3. API ENDPOINTS

**POST /api/documents/upload**
- Purpose: Upload a new file (PDF or other supported type).
- Input: multipart/form-data (file), user_id (optional).
- Output: document_id, status.

**GET /api/documents/{document_id}**
- Purpose: Fetch document processing status and basic metadata.
- Output: id, filename, status, created_at.

**GET /api/documents/{document_id}/pages**
- Purpose: Fetch extracted text per page.
- Output: list of { page_number, raw_text }.

**POST /api/query**
- Purpose: Ask a question about uploaded content (for AI/RAG use-cases).
- Input: question, optional document_id.
- Output: answer, supporting context/snippets.
"""

    # 4) PSEUDO-CODE
    pseudo_section = f"""### 4. PSEUDO-CODE WORKFLOW

High-level requirement:
"{requirement}"

**Document Processing Flow**

function upload_document(file, user_id):
    doc_id = save_document_metadata(file.name, user_id)
    save_file_to_storage(file, doc_id)
    enqueue_task('process_document', doc_id)
    return doc_id

function process_document(doc_id):
    file_path = get_document_path(doc_id)
    pages = extract_pages(file_path)          # using PDF/text library
    for page_no, text in pages:
        save_page(doc_id, page_no, text)
    update_document_status(doc_id, 'processed')

**Question Answering / Retrieval Flow (if AI/RAG is needed)**

function ask_question(question, optional_doc_id):
    if optional_doc_id:
        pages = get_pages_for_document(optional_doc_id)
    else:
        pages = get_recent_pages_for_user()

    # In a real system you might embed text and use vector search:
    context = simple_keyword_search(pages, question)
    answer = basic_answer_generator(context, question)

    log_query(question, answer)
    return answer
"""

    # 5) SYSTEM NOTES
    notes_section = """### 5. SYSTEM NOTES

- This design is intentionally simple so it can be implemented quickly and extended later.
- For production AI features, you can replace `simple_keyword_search` with a vector database
  such as FAISS, Chroma, or PostgreSQL pgvector.
- Use background workers (Celery, RQ, or FastAPI background tasks) to process large files
  asynchronously so that uploads stay fast.
- Add authentication (JWT/session) around all APIs that expose user-specific data.
"""

    full_architecture = "\n\n".join(
        [modules_section, db_section, api_section, pseudo_section, notes_section]
    )

    return {
        "requirement": requirement,
        "modules": modules,
        "architecture": full_architecture,
    }
