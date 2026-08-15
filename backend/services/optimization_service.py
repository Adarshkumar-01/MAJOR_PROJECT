def suggest_optimization(algorithm: str, complexity: str):

    suggestions = {

        "Linear Search": {
            "better": "Binary Search",
            "current": "O(n)",
            "improved": "O(log n)",
            "message": "Consider using Binary Search to reduce time complexity."
        },

        "Bubble Sort": {
            "better": "Merge Sort or Quick Sort",
            "current": "O(n^2)",
            "improved": "O(n log n)",
            "message": "Bubble Sort is inefficient for large datasets. Use Merge Sort or Quick Sort."
        },

        "Selection Sort": {
            "better": "Merge Sort",
            "current": "O(n^2)",
            "improved": "O(n log n)",
            "message": "Selection Sort has poor scalability. Merge Sort performs better."
        },

        "Binary Search": {
            "better": None,
            "current": "O(log n)",
            "improved": "Optimal",
            "message": "Good job! Binary Search is already an optimal algorithm."
        },

        "Merge Sort": {
            "better": None,
            "current": "O(n log n)",
            "improved": "Optimal",
            "message": "Merge Sort is an efficient divide-and-conquer algorithm."
        }
    }

    if algorithm in suggestions:

        info = suggestions[algorithm]

        return {
            "better_algorithm": info["better"],
            "current_complexity": info["current"],
            "improved_complexity": info["improved"],
            "message": info["message"]
        }

    return {
        "better_algorithm": None,
        "current_complexity": complexity,
        "improved_complexity": None,
        "message": "No optimization suggestion available."
    }