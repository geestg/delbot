import os

# Root project folder
ROOT_DIR = "."

# Struktur folder & file
structure = {
    "backend": {
        "app": {
            "api": {
                "routes": {
                    "chat.py": "",
                    "auth.py": "",
                    "upload.py": "",
                    "analytics.py": "",
                    "recommendation.py": "",
                },
                "dependencies.py": "",
            },

            "core": {
                "config.py": "",
                "security.py": "",
                "logging.py": "",
                "constants.py": "",
            },

            "orchestration": {
                "intent_classifier.py": "",
                "task_router.py": "",
                "complexity_analyzer.py": "",
                "workflow_manager.py": "",
            },

            "ai": {
                "llm": {
                    "qwen72b.py": "",
                    "prompts": {}
                },

                "slm": {
                    "qwen3b.py": "",
                },

                "vlm": {
                    "qwen2vl.py": "",
                },

                "embedding": {
                    "bge_m3.py": "",
                },

                "reranker": {
                    "bge_reranker.py": "",
                },
            },

            "rag": {
                "ingestion": {
                    "pdf_loader.py": "",
                    "chunking.py": "",
                    "metadata_extractor.py": "",
                    "embedding_pipeline.py": "",
                },

                "retrieval": {
                    "vector_search.py": "",
                    "rerank.py": "",
                    "context_builder.py": "",
                },

                "pipelines": {
                    "academic_qa.py": "",
                    "title_generation.py": "",
                    "research_analysis.py": "",
                },
            },

            "database": {
                "postgres.py": "",
                "qdrant.py": "",
                "redis.py": "",
                "minio.py": "",
            },

            "services": {
                "chat_service.py": "",
                "upload_service.py": "",
                "analytics_service.py": "",
                "recommendation_service.py": "",
                "document_service.py": "",
            },

            "models": {
                "user.py": "",
                "chat.py": "",
                "document.py": "",
                "research.py": "",
            },

            "schemas": {
                "chat_schema.py": "",
                "auth_schema.py": "",
                "document_schema.py": "",
            },

            "main.py": "",
        },

        "requirements.txt": "",
        "Dockerfile": "",
        "docker-compose.yml": "",
    },

    "frontend": {
        "src": {
            "pages": {},
            "components": {},
            "layouts": {},
            "services": {},
            "store": {},
        },

        "package.json": "",
        "vite.config.js": "",
    },

    "models": {
        "embedding": {},
        "reranker": {},
        "slm": {},
        "llm": {},
        "vlm": {},
    },

    "storage": {
        "documents": {},
        "cache": {},
        "logs": {},
    },

    "scripts": {
        "setup.sh": "",
        "ingest_data.py": "",
        "test_pipeline.py": "",
    },

    "README.md": "",
}


def create_structure(base_path, structure_dict):
    for name, content in structure_dict.items():
        path = os.path.join(base_path, name)

        # Jika dictionary = folder
        if isinstance(content, dict):
            os.makedirs(path, exist_ok=True)
            print(f"[DIR]  {path}")

            # Tambahkan __init__.py otomatis
            init_file = os.path.join(path, "__init__.py")
            if not os.path.exists(init_file):
                with open(init_file, "w") as f:
                    f.write("")

            create_structure(path, content)

        # Jika file
        else:
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)

            print(f"[FILE] {path}")


# Buat root folder
os.makedirs(ROOT_DIR, exist_ok=True)

# Generate semuanya
create_structure(ROOT_DIR, structure)

print("\nProject structure berhasil dibuat.")