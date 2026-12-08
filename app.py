
from fastapi import FastAPI, Query
from fastapi.responses import JSONResponse
from jobfeed.feed import load, search

app = FastAPI(title="Job Feed API")


@app.get("/jobs")
def get_jobs(
    city: str | None = None,
    role_contains: str | None = None,
    fresher_only: bool = Query(default=True)
):
    try:
        jobs = load()

        results = search(
            jobs,
            city=city,
            role_contains=role_contains,
            fresher_only=fresher_only
        )

        return {
            "count": len(results),
            "jobs": results
        }

    except FileNotFoundError:
        return JSONResponse(
            status_code=404,
            content={"error": "Jobs data file not found"}
        )

    except (KeyError, TypeError, ValueError) as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e)}
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
