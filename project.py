from helpers import Relativistic, Gravitational
from tkinter import Tk, Frame, Button, Label, Entry, StringVar, PhotoImage

# Initialize window
window = Tk()
window.geometry("420x420")
window.title("Time Dilation Calculator")

# Image from emoji.aranja.com
icon = PhotoImage(file="hourglass_flowing_sand.png")
window.iconphoto(True, icon)
window.config(bg="#040f13")

# Navigation bar
nav_frame = Frame(window, bg="#bee0ec")
nav_frame.pack(anchor="nw", fill="x")

# Relativistic time dilation and Gravitational time dilation and their options
button_frame = Frame(window)
options_frame = Frame(window, bg="#1e7898")

# Input fields
entry_frame = Frame(window)


def main():

    def home():
        """
        The home interface.
        """
        # Clear widgets (if any)
        clear()

        show_home_button()
        button_frame.pack(expand=True, fill="both")
        relativistic_button = Button(
            button_frame,
            text="Relativistic time dilation",
            background="#040f13",
            fg="#66b6d2",
            activebackground="#66b6d2",
            activeforeground="#040f13",
            command=provide_options_relativistic,
        )
        gravitational_button = Button(
            button_frame,
            text="Gravitational time dilation",
            background="#040f13",
            fg="#66b6d2",
            activebackground="#66b6d2",
            activeforeground="#040f13",
            command=provide_options_gravitational,
        )
        relativistic_button.pack(expand=True, fill="both")
        gravitational_button.pack(expand=True, fill="both")

    def clear(nav_buttons=False):
        """
        Prevent widgets from stacking.
        """
        if not nav_buttons:
            for frame in window.winfo_children():
                if frame == nav_frame:
                    continue
                for widget in frame.winfo_children():
                    widget.pack_forget()
                frame.pack_forget()
        else:
            for button in nav_frame.winfo_children():
                button.pack_forget()

    def show_home_button(with_back_button=False):
        """
        Shows home button as a navigation button which leads to the main interface.
        """

        # Change position when back button appears
        if not with_back_button:
            # Clear widgets (if any)
            clear(True)
            home_button = Button(
                nav_frame,
                text="home",
                bg="#165a72",
                fg="white",
                relief="raised",
                activebackground="#2596be",
                command=home,
            )
            home_button.pack(side="left")
        else:
            home_button = Button(
                nav_frame,
                text="home",
                bg="#165a72",
                fg="white",
                relief="raised",
                activebackground="#2596be",
                command=home,
            )
            home_button.pack(side="left")

    def show_back_button(command):
        """
        Shows back button as a navigation button which leads to the previous interface.
        """
        # Clear widgets (if any)
        clear(True)
        back_button = Button(
            nav_frame,
            text="⬅️",
            bg="#165a72",
            fg="white",
            relief="raised",
            activebackground="#2596be",
            command=command,
        )
        back_button.pack(side="left")
        # Enable home button changing position feature
        show_home_button(True)

    def provide_options_relativistic():
        """
        Shows options for calculating relativistic time dilation
        """
        # Clear widgets (if any)
        clear()

        # Define how to go back
        def go_back():
            home()

        show_back_button(go_back)

        # Select observer
        options_frame.pack(expand=True, fill="both")
        stationary_observer = Button(
            options_frame,
            text="Calculate time seen by sationary observer",
            background="#040f13",
            fg="#66b6d2",
            activebackground="#66b6d2",
            activeforeground="#040f13",
            command=render_stationary_SR,
        )
        stationary_observer.pack(expand=True, fill="x")
        in_rest_observer = Button(
            options_frame,
            text="Calculate time in rest frame",
            background="#040f13",
            fg="#66b6d2",
            activebackground="#66b6d2",
            activeforeground="#040f13",
            command=render_rest_SR,
        )
        in_rest_observer.pack(expand=True, fill="x")

    def render_stationary_SR():
        """
        Shows GUI for calculating relativistic time dilation for stationary observer based on Special Relativity
        """

        # Clear widgets (if any)
        clear()

        # Define how to go back
        def go_back():
            provide_options_relativistic()

        show_back_button(go_back)

        # Do calculations and update result
        def calculate_time_SR(t0, v):

            def show_result(time):
                result.set(f"{time} seconds")

            try:
                t0 = t0.get()
                v = v.get()
                relativistic = Relativistic(t0=t0, v=v)
                relativistic.calculate_dilated_time()
                show_result(relativistic.t)
            except ValueError:
                result.set("Please provide valid values")
            except ZeroDivisionError:
                result.set("Velocity must be less than the speed of light")

        # Main container frame
        entry_frame.pack(expand=True)

        # Time input section
        t0_frame = Frame(entry_frame, bg="#040f13")
        t0_frame.pack(expand=True, fill="both")
        t0_label = Label(
            t0_frame,
            text="Time in rest frame (seconds):",
            anchor="e",
            bg="#040f13",
            fg="#66b6d2",
        )
        t0_label.pack(side="left", expand=True, fill="both")
        t0 = Entry(t0_frame, bg="#66b6d2", fg="#040f13")
        t0.pack(side="left")

        # Velocity input section
        v_frame = Frame(entry_frame, bg="#040f13")
        v_frame.pack(expand=True, fill="both")
        v_label = Label(
            v_frame,
            text="Velocity (meters per second):",
            anchor="e",
            bg="#040f13",
            fg="#66b6d2",
        )
        v_label.pack(side="left", expand=True, fill="both")
        v = Entry(v_frame, bg="#66b6d2", fg="#040f13")
        v.pack(side="left")

        # Calculate button section
        calculate = Button(
            entry_frame,
            text="Calculate",
            background="#66b6d2",
            fg="#040f13",
            activebackground="#040f13",
            activeforeground="#66b6d2",
            command=lambda: calculate_time_SR(t0, v),
        )
        calculate.pack(expand=True, fill="both")

        # Result display
        result = StringVar()
        result.set("Time seen by stationary observer (seconds)")
        result_label = Label(
            entry_frame,
            textvariable=result,
            bg="#040f13",
            fg="#66b6d2",
            font=("Arial", 10, "bold"),
        )
        result_label.pack(expand=True, fill="both")

    def render_rest_SR():
        """
        Shows GUI for calculating time dilation for observer in rest frame based on Special Relativity
        """
        # Clear widgets (if any)
        clear()

        # Define how to go back
        def go_back():
            provide_options_relativistic()

        show_back_button(go_back)

        # Do calculation and update result
        def calculate_time_SR(t, v):

            def show_result(time):
                result.set(f"{time} seconds")

            try:
                t = t.get()
                v = v.get()
                relativistic = Relativistic(t=t, v=v)
                relativistic.calculate_proper_time()
                show_result(relativistic.t0)
            except ValueError:
                result.set("Please provide valid values")
            except ZeroDivisionError:
                result.set("Velocity must be less than the speed of light")

        # Main container frame
        entry_frame.pack(expand=True)

        # Time input section
        t_frame = Frame(entry_frame, bg="#040f13")
        t_frame.pack(expand=True, fill="both")
        t_label = Label(
            t_frame,
            text="Time seen by stationary observer (seconds):",
            anchor="e",
            bg="#040f13",
            fg="#66b6d2",
        )
        t_label.pack(side="left", expand=True, fill="both")
        t = Entry(t_frame, bg="#66b6d2", fg="#040f13")
        t.pack(side="left")

        # Velocity input section
        v_frame = Frame(entry_frame, bg="#040f13")
        v_frame.pack(expand=True, fill="both")
        v_label = Label(
            v_frame,
            text="Velocity (meters per second):",
            anchor="e",
            bg="#040f13",
            fg="#66b6d2",
        )
        v_label.pack(side="left", expand=True, fill="both")
        v = Entry(v_frame, bg="#66b6d2", fg="#040f13")
        v.pack(side="left")

        # Calculate button section
        calculate = Button(
            entry_frame,
            text="Calculate",
            background="#66b6d2",
            fg="#040f13",
            activebackground="#040f13",
            activeforeground="#66b6d2",
            command=lambda: calculate_time_SR(t, v),
        )
        calculate.pack(expand=True, fill="both")

        # Result display
        result = StringVar()
        result.set("Time in rest frame (seconds)")
        result_label = Label(
            entry_frame,
            textvariable=result,
            bg="#040f13",
            fg="#66b6d2",
            font=("Arial", 10, "bold"),
        )
        result_label.pack(expand=True, fill="both")

    def provide_options_gravitational():
        """
        Shows options for calculating gravitational time dilation
        """
        # Clear widgets (if any)
        clear()

        # Define how to go back
        def go_back():
            home()

        show_back_button(go_back)

        # Select observer
        options_frame.pack(expand=True, fill="both")
        stationary_observer = Button(
            options_frame,
            text="Calculate time seen by sationary observer",
            background="#040f13",
            fg="#66b6d2",
            activebackground="#66b6d2",
            activeforeground="#040f13",
            command=render_stationary_GR,
        )
        stationary_observer.pack(expand=True, fill="x")
        in_rest_observer = Button(
            options_frame,
            text="Calculate time in rest frame",
            background="#040f13",
            fg="#66b6d2",
            activebackground="#66b6d2",
            activeforeground="#040f13",
            command=render_rest_GR,
        )
        in_rest_observer.pack(expand=True, fill="x")

    def render_stationary_GR():
        # Clear widgets (if any)
        clear()

        # Define how to go back
        def go_back():
            provide_options_gravitational()

        show_back_button(go_back)

        # Do calculation and update result
        def calculate_time_GR(t0, r, m):

            def show_result(time):
                result.set(f"{time} seconds")

            try:
                t0 = t0.get()
                r = r.get()
                m = m.get()
                graviational = Gravitational(t0=t0, r=r, m=m)
                graviational.calculate_dilated_time()
                show_result(graviational.t)
            except ValueError:
                result.set("Please provid valid values")
            except ArithmeticError:
                result.set("Radius lies within the Schwarzchild radius")

        # Main container frame
        entry_frame.pack(expand=True)

        # Time input section
        t0_frame = Frame(entry_frame, bg="#040f13")
        t0_frame.pack(expand=True, fill="both")
        t0_label = Label(
            t0_frame,
            text="Time seen by stationary observer (seconds):",
            anchor="e",
            bg="#040f13",
            fg="#66b6d2",
        )
        t0_label.pack(side="left", expand=True, fill="both")
        t0 = Entry(t0_frame, bg="#66b6d2", fg="#040f13")
        t0.pack(side="left")

        # Radius input section
        r_frame = Frame(entry_frame, bg="#040f13")
        r_frame.pack(expand=True, fill="both")
        r_label = Label(
            r_frame, text="Radius (km):", anchor="e", bg="#040f13", fg="#66b6d2"
        )
        r_label.pack(side="left", expand=True, fill="both")
        r = Entry(r_frame, bg="#66b6d2", fg="#040f13")
        r.pack(side="left")

        # Mass input section
        m_frame = Frame(entry_frame, bg="#040f13")
        m_frame.pack(expand=True, fill="both")
        m_label = Label(
            m_frame, text="Mass (solar masses):", anchor="e", bg="#040f13", fg="#66b6d2"
        )
        m_label.pack(side="left", expand=True, fill="both")
        m = Entry(m_frame, bg="#66b6d2", fg="#040f13")
        m.pack(side="left")

        # Calculate button section
        calculate = Button(
            entry_frame,
            text="Calculate",
            background="#66b6d2",
            fg="#040f13",
            activebackground="#66b6d2",
            activeforeground="#040f13",
            command=lambda: calculate_time_GR(t0, r, m),
        )
        calculate.pack(expand=True, fill="both")

        # Result display
        result = StringVar()
        result.set("Time seen by stationary observer (seconds)")
        result_label = Label(
            entry_frame,
            textvariable=result,
            bg="#040f13",
            fg="#66b6d2",
            font=("Arial", 10, "bold"),
        )
        result_label.pack(expand=True, fill="both")

    def render_rest_GR():
        # Clear widgets (if any)
        clear()

        # Define how to go back
        def go_back():
            provide_options_gravitational()

        show_back_button(go_back)

        # Do calculation and update result
        def calculate_time_GR(t, r, m):

            def show_result(time):
                result.set(f"{time} seconds")

            try:
                t = t.get()
                r = r.get()
                m = m.get()
                graviational = Gravitational(t=t, r=r, m=m)
                graviational.calculate_proper_time()
                show_result(graviational.t0)
            except ValueError:
                result.set("Please provid valid values")
            except ArithmeticError:
                result.set("Radius lies within the Schwarzchild radius")

        # Main container frame
        entry_frame.pack(expand=True)

        # Time input section
        t_frame = Frame(entry_frame, bg="#040f13")
        t_frame.pack(expand=True, fill="both")
        t_label = Label(
            t_frame,
            text="Time in rest frame (seconds):",
            anchor="e",
            bg="#040f13",
            fg="#66b6d2",
        )
        t_label.pack(side="left", expand=True, fill="both")
        t = Entry(t_frame, bg="#66b6d2", fg="#040f13")
        t.pack(side="left")

        # Radius input section
        r_frame = Frame(entry_frame, bg="#040f13")
        r_frame.pack(expand=True, fill="both")
        r_label = Label(
            r_frame, text="Radius (km):", anchor="e", bg="#040f13", fg="#66b6d2"
        )
        r_label.pack(side="left", expand=True, fill="both")
        r = Entry(r_frame, bg="#66b6d2", fg="#040f13")
        r.pack(side="left")

        # Mass input section
        m_frame = Frame(entry_frame, bg="#040f13")
        m_frame.pack(expand=True, fill="both")
        m_label = Label(
            m_frame, text="Mass (solar masses):", anchor="e", bg="#040f13", fg="#66b6d2"
        )
        m_label.pack(side="left", expand=True, fill="both")
        m = Entry(m_frame, bg="#66b6d2", fg="#040f13")
        m.pack(side="left")

        # Calculate button section
        calculate = Button(
            entry_frame,
            text="Calculate",
            background="#66b6d2",
            fg="#040f13",
            activebackground="#66b6d2",
            activeforeground="#040f13",
            command=lambda: calculate_time_GR(t, r, m),
        )
        calculate.pack(expand=True, fill="both")

        # Result display
        result = StringVar()
        result.set("Time in rest frame (seconds)")
        result_label = Label(
            entry_frame,
            textvariable=result,
            bg="#040f13",
            fg="#66b6d2",
        )
        result_label.pack(expand=True, fill="both")

    # Home interface
    home()

    # Open window
    window.mainloop()


if __name__ == "__main__":
    main()
