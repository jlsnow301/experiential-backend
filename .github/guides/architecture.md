# App architecture

This app is structured into layers as such

1. App layer - calls submodules
2. System layer - sets system variables and begins main process
3. Company layer - if present, handles each individual company
4. Tool layer - utilities, helper functions

### Customizing the app

Much of the app's functionality is controlled by constants in the `common/contants.py` file.
