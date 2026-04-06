# Time Dilation Calculator

---

## Video Demo: [Time Dilation Calculator Project Overview](https://youtu.be/qs9zOwbxW4E)

### Description

#### Introduction

Time dilation is a major concept in Einstein's theory of relativity. It basically describes how time is measured differently by two observers under certain conditions. We have time dilation in special relativity which describes how time changes for a moving observer relative to a stationary observer and there is gravitational time dilation which is about how gravity slows down time due to the curvature a mass causes to spacetime. I made this program because I am interested in Physics and Space and especially intriguied by time as a forth dimension. That's what motivated me to build this program.

#### Purpose

The purpose of this program is to help people interested in relativity theory or physics students to be able to calculate time dilation. The program offers various calculation settings. The results are accurate up to the 20th decimal place.

#### Features

The program has relativisitic time dilation interface which has two calculation options "Calculate time seen by stationary observer" and "Calculate time seen by stationary observer". There is also gravitational time dilation interface that has two calculations options. Like relativistic time dilation options, it has "Calculate time seen by stationary observer" option and "Calculate time in reference frame" option. The program also is a GUI program which is user friendly so users with no technical background can use it. The program calculates the results accurately and handles floating point imprecision well up to the 20th decimal place. Additionally, it handles extreme values such as velocities close the speed of light.

#### User Interface

When the program launches, the user has two options as buttons. One is relativistic time dilation and the other is gravitational time dilation and each one has its options as mentioned above as buttons as well.
There is a simple navigation bar that has a home button and a back button. The user can navigate through interfaces or go back to the home interface.

#### Technical Details

The program is written in Python. It uses Python built-in modules `decimal` and `tkinter`.
The main program file (project.py) includes tkinter used for GUI rendering and helpers for calculations. It starts with handling the windows configurations like size, color, title, and icon. Then it defines and configures frames: `nav_frame` (navigation frame), `button_frame`- `options_frame` - `entry_frame`. It has ten functions beside **main()** funtion.
(1) **home()** function is responsible for showing the main interface. It renders the options buttons of "Relativistic time dilation" and "Gravitational time dilation". It calls:
(2) **clear()** function which removes any packed widgets avoiding widgets or frames from stacking. `home()` also calls:
(3) **show_home_button()** function which shows the home button as a navigation button which leads to the main interface. It takes a bool as an argument with the default set to `False` to dynamically change position beside back button.
(4) **show_back_button()** function shows back button in the navigation frame. The back button returns back to the previous interface. It calls `clear()` and calls `show_home_button(True)` for dynamic positionings.
(5)**provide_options_relativistic()** calls `clear()` and has a nested function `go_back()` and pass it as an argument to `show_back_button(go_back)` so the back button knows what to show. Then it shows two buttons "Calculate time seen by stationary observer" and "Calculate time in rest frame".
(6) **render_stationary_SR()** calls `clear()`. Defines where to `go_back()`. It has a nested function `calculate_time_SR()` that expected `t0` and `v` and has a nested function `show_result()` that takes time as an argument. It takes user inputs from `t0` and `v` entries, insantantiates a `Relativistic` object passing `t0` and `v`, and using `calculate_dilated_time()` method. Then it calls itself passing the result. Back to `render_stationary_SR()`, the function renders `entry_frame` for `t0` frame with `entry` and `label`, `v_frame` with `entry` and `label`, `calculate button`, and `result_label`. `result_label`'s `textvariable` argument is set to result which is set to a `StringVar` updated by `calculate_time_SR()`'s submethod `show_result()`.
(7) **render_rest_SR()** calls `clear()`, defines `go_back()`, and calls `show_back_button(go_back)`. It has nested function `calculate_time_SR(t, v)` which has a nested function `show_result(time)`. `show_result(time)` gets user's entered values for `t` and `v` entries and uses `Relativistic` class to calculate `t0`. Back to `render_rest_SR()`, the function render `entry_frame` for `t_frame` with `entry` and `label`, `v_frame` with `entry` and `label`, `calculate_button`, and `result_label`. `result_label`'s `textvariable` argument is set to result which is set to a `StringVar` updated by calculate_time_SR()'s submethod `show_result()`.
(8) **provide_option_gravitational** calls `clear()` to avoid frame stacking and defines `go_back()` to pass to `show_back_button(go_back)`. It shows "Calculate time seen by stationary observer" and "Calculate time in rest frame".
(9) **render_statoinary_GR()** calls `clear()`, defines `go_back()` and calls `show_back_button(go_back)`. It has a nested function `caculate_time_GR(t0, r, m)` which has a nested function `show_result(time)` that gets `t0`, `r`, and `m` from their entries. It creates `Graviational` object and use `calculate_dilated_time()` method. Then the function calls itself passing `t` attribute. `render_stationary_GR()` then goes to handle the geometry of required entries, `calculate_button`, and updating result.
(10) **render_rest_GR()** calls `clear()`, defines `go_back()`, and calls `show_back_button(go_back)`. It has a nested function `caculate_time_GR(t, r, m)` which has a nested function `show_result(time)` that gets `t`, `r`, and `m` from their entries. It creates `Graviational` object and use `calculate_proper_time()` method. The function then calls itself passing `t0` attribute. `render_rest_GR()` then goes to handle the geometry of required entries, `calculate_button` and updating result.
Lastly, the `main()` function calls `home()` so the program runs rendering the main interface.

The program has a helper file (helpers.py) which handles the logic and calculations of the program. It imports `decimal` module for handling precise calculations up to 20th decimal place.
It defines `C`, the speed of light, `G`, the gravitational constant, and `M_sun`, solar mass, as a global constants. There are two classes:
(1) **Relativistic** calculates time dilation according special relativity. It takes `t` which is dilated time (time of stationary observer), `t0` which is proper time (time of a moving observer), and `v` which is velocity as arugments.
It shows error when: no argument provided, no `t` or `t0`, `t` and `t0` both provided, invalid arguments, `v` is not provided, and `v` is equal to or more than the speed of light.
It has two methods; `calculate_dilated_time()` which obviously calculates dilated time given proper time and `calculate_proper_time()` which calculates proper time given dilated time.
`calculate_dilated_time()` raises error when `t` is provided instead of `t0`. `calculate_proper_time()` also raises error when `t0` is provided instead of `t`. Then we have `t` and `t0` as object attributes.
(2) **Gravitational** calculates gravitational time dilation. It takes t which is dilated time (time of stationary observer), `t0` which is proper time (time of moving observer), `r` which is radius, and `m` which is mass as arugments. It has two methods; `calculate_dilated_time()` which obviously calculates dilated time given proper time and `calculate_proper_time()` which calculates proper time given dilated time.

It shows error when: no argument provided, no `t` or `t0`, `t` and `t0` both provided, `r` is not provided, `m` is not provided, invalid arguments, and `r` is equal to or less than the schwarzschild radius.
It has two methods; `calculate_dilated_time()` which obviously calculates dilated time given proper time and `calculate_proper_time()` which calculates proper time given dilated time.
`calculate_dilated_time()` raises error when `t` is provided instead of `t0`. `calculate_proper_time()` also raises error when `t0` is provided instead of `t`. Then we have `t` and `t0` as object attributes.

The test file (test_project.py) imports `pytest` for testing, `decimal` for comparing results - since we can't compare `Decimal` with a `Float` - and `re` for matching some expressions. It test helpers.py classes for handling errors, calculating correclty, and handling extreme values.

#### Challenges

When I come up with project idea, the project seemed easy to do at first hand. But when coding, that impression started to change dramatically. I faced two major challenges. One is handling the floating point imprecision and errors in extreme values such as near schwarzchild radius values. Calculations that had seemed working correctly in normal values broke at the extremes. Rounding results caused the calculations to change dramatically at the extremes. I had to handle these and take a quick (not so quick) look at the documentation of decimal module. The second challenge is the tkinter module. Although it is easiest GUI module in Python. I took hard time to learn it. It's the first time for me building a GUI program. Most of the building time was spent on dealing with the layout of the program, how to show things properly, how to avoid frame stacking, etc.
