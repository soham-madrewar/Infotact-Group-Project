
import asyncio

from meshweaver.task_network import submit_task


def calculate_sum(a, b):
    return a + b


def complex_matrix_calculation(matrix_a, matrix_b):
    # Perform matrix multiplication.
    rows_a = len(matrix_a)
    cols_a = len(matrix_a[0])
    cols_b = len(matrix_b[0])

    result = []

    for i in range(rows_a):
        row = []

        for j in range(cols_b):
            value = 0

            for k in range(cols_a):
                value += matrix_a[i][k] * matrix_b[k][j]

            row.append(value)

        result.append(row)

    # Calculate the sum of squares of all result elements.
    sum_of_squares = sum(
        value ** 2
        for row in result
        for value in row
    )

    return {
        "matrix": result,
        "sum_of_squares": sum_of_squares
    }


async def handle_peer(reader, writer):
    from meshweaver.task_network import handle_peer as process_task

    await process_task(reader, writer)


async def main():

    print("Starting MeshWeaver TCP task server...")

    server = await asyncio.start_server(
        handle_peer,
        "127.0.0.1",
        9999
    )

    print("TCP task server running on port 9999")

    try:
        print("\nTEST 1: Basic task transfer")

        result = await submit_task(
            "127.0.0.1",
            9999,
            calculate_sum,
            100,
            200
        )

        print("Result:", result)

        if result == 300:
            print("PASS: Basic task executed successfully.")
        else:
            print("FAIL: Incorrect basic task result.")

        print("\nTEST 2: Complex mathematical task")

        matrix_a = [
            [1, 2],
            [3, 4]
        ]

        matrix_b = [
            [5, 6],
            [7, 8]
        ]

        result = await submit_task(
            "127.0.0.1",
            9999,
            complex_matrix_calculation,
            matrix_a,
            matrix_b
        )

        expected_result = {
            "matrix": [
                [19, 22],
                [43, 50]
            ],
            "sum_of_squares": 5194
        }

        print("Remote result:", result)

        if result == expected_result:
            print("PASS: Complex mathematical task executed remotely.")
        else:
            print("FAIL: Incorrect mathematical result.")

        print("\nTEST 3: Unavailable peer")

        try:
            await submit_task(
                "127.0.0.1",
                9998,
                calculate_sum,
                10,
                20
            )

            print("FAIL: Unavailable peer was not detected.")

        except (ConnectionRefusedError, OSError, TimeoutError) as error:
            print("PASS: Unavailable peer detected:", error)

    finally:
        server.close()
        await server.wait_closed()


if __name__ == "__main__":
    asyncio.run(main())
