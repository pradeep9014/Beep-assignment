from flask import Flask, request, jsonify
from jobfeed.feed import load, search

app = Flask(__name__)

@app.route("/jobs", methods=["GET"])
def get_jobs():
    city = request.args.get("city")
    role_contains = request.args.get("role_contains")

    fresher_only = (
        request.args.get("fresher_only", "true").lower() == "true"
    )

    try:
        jobs = load()

        results = search(
            jobs,
            city=city,
            role_contains=role_contains,
            fresher_only=fresher_only
        )

        return jsonify({
            "count": len(results),
            "jobs": results
        }), 200

    except FileNotFoundError:
        return jsonify({"error": "Jobs data file not found"}), 404

    except (KeyError, TypeError, ValueError) as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)