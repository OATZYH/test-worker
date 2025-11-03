from fastapi import FastAPI
import uvicorn
import os

app = FastAPI()


@app.get("/health")
def health():
    return {"ok": True}


# other routers, etc.

if __name__ == "__main__":
    port = int(os.getenv("PORT", "7071"))
    uvicorn.run(app, host="127.0.0.1", port=port, workers=1)
