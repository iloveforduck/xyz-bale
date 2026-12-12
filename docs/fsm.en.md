# 🔄 Finite State Machine (FSM) & Forms

Many advanced bots (registration flows, shops, polls, support bots) need to collect user information step by step. **XyzBale** ships a unified state-management system similar to modern Python frameworks.

---

## 1. Defining states (`StatesGroup`)

Define conversation steps with the `StatesGroup` class and `State` objects:

```python
from xyz_bale_core.fsm import StatesGroup, State

class RegistrationForm(StatesGroup):
    waiting_for_name = State()
    waiting_for_age = State()
    waiting_for_phone = State()
```

---

## 2. Full multi-step registration bot example

In this scenario, the bot enters the first step on `/register`, saves the user's data at each step, and moves to the next one:

```python
from xyz_bale_core import Client, events, filters
from xyz_bale_core.fsm import StatesGroup, State, FSMContext

app = Client.from_firefox()

class RegistrationForm(StatesGroup):
    name = State()
    age = State()

# step 1: start registration
@app.on(events.NewMessage(pattern=r"^/register$"))
async def start_register(event, state: FSMContext):
    await state.set_state(RegistrationForm.name)
    await event.reply("Welcome to registration! 🌸\nPlease send your full name:")

# step 2: receive the name, ask for age
@app.on(events.NewMessage(state=RegistrationForm.name))
async def process_name(event, state: FSMContext):
    # store data in the state memory
    await state.update_data(full_name=event.text)

    # move to the next state
    await state.set_state(RegistrationForm.age)
    await event.reply(f"Thanks, {event.text}! Now please enter your age as a number:")

# step 3: receive age and finish
@app.on(events.NewMessage(state=RegistrationForm.age))
async def process_age(event, state: FSMContext):
    if not event.text.isdigit():
        await event.reply("⚠️ Please enter your age using digits only:")
        return

    data = await state.get_data()
    user_name = data.get("full_name")
    user_age = event.text

    # clear the user's state
    await state.clear()

    summary = (
        "✅ Registration completed successfully!\n"
        f"• Name: {user_name}\n"
        f"• Age: {user_age}\n\n"
        "Your information was saved successfully."
    )
    await event.reply(summary)

app.run()
```

---

## 3. Key `FSMContext` methods

| Method | Parameters | Description |
| :--- | :--- | :--- |
| `await state.set_state(state)` | a `State` object | Set the current user's new step |
| `await state.get_state()` | — | Get the user's current state name |
| `await state.update_data(**kwargs)` | key/value pairs | Store and accumulate temporary data for the user |
| `await state.get_data()` | — | Return a dict of all data stored so far |
| `await state.clear()` | — | Fully reset the user's state and temporary data |
