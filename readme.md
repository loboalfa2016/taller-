Emanuel Sandoval:
   ##  `add()` Function – Create Tasks

   ###  Description

    The `add()` function allows registering one or multiple tasks within the system.
    It is part of the **Create (C in CRUD)** operation and stores information in memory using a global dictionary called `tasks`.

    ---

   ###  Storage Structure

    A dictionary is used where:

    * The **key** is an integer (`n`) that works as the task identifier.
    * The **value** is a list containing the task data in the following order:

    | Position | Data           |
    | -------- | -------------- |
    | 0        | Title          |
    | 1        | Description    |
    | 2        | Priority (1–5) |
    | 3        | Status (1–3)   |

   #### Internal example:

    ```python
    tasks = {
        0: ["Study Python", "Review functions", 3, 1],
        1: ["Exercise", "30 minutes", 2, 2]
    }
    ```

    ---

   ### ⚙ How It Works

   1. **Identifier Initialization**

   * A variable `n = 0` is defined and used as the index for each task.

   2. **Base Structure Creation**

    * An empty list is created and assigned to the key `n`:

        ```python
        tasks[n] = []
        ```

    3. **Data Collection**

    * The system prompts the user to enter:

        * Title
        * Description
        * Priority (between 1 and 5)
        * Status (1 = To Do, 2 = In Process, 3 = Done)
    * Each value is added to the list using the `.append()` method.

    4. **Validations**

    * `while` loops are used to ensure:

        * Priority is between 1 and 5.
        * Status is between 1 and 3.
    * If the entered value is invalid, the system requests the input again.

    5. **Identifier Increment**

    * After saving the task:

        ```python
        n += 1
        ```

    * This ensures the next task receives a new identifier.

    6. **Repetition Control**

    * The user is asked whether they want to add another task.
    * If the response is different from `"s"`, the main loop stops.

    ---

   ###  Result

    The function allows:
