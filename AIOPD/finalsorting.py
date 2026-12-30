import tkinter as tk #for grpachics only. important to run another graphical thing so all in one. 
from tkinter import ttk #for graphics only
import random #to generate my new numbers every time i run the code

class something:

    def __init__(self, root):
        self.root = root
        self.root.title("Sorting Algorithm Visualizer")
        self.root.geometry("1000x700")
        self.root.resizable(False, False)

        #this below will type values in it. where random valuse will generated. for some reason

        self.values = []
        self.running = False
        self.paused = False
        self.generator = None 

        self.comparisons = 0 #how many times it checked x>y
        self.swaps = 0  #swaps. it means, how many position are change. like n-1 is maximum position change which could happen for the first element only
        # top controls (like options to choose algos)
        controls = tk.Frame(root)
        controls.pack(pady=10)

        tk.Label(
            controls,
            text="Algorithm:"
        ).pack(side=tk.LEFT, padx=5)

        self.algorithm = ttk.Combobox(
            controls,
            values=[ #options for algos. if i change this. algo not change. just display thing
                "Bubble Sort",
                "Selection Sort",
                "Quick Sort"
            ],
            state="readonly",
            width=15
        )

        self.algorithm.current(0)
        self.algorithm.pack(side=tk.LEFT, padx=5)

        # Buttons, where we can select the program to stop, reset,start.
        tk.Button(
            controls,
            text="Randomize",
            command=self.randomize
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            controls,
            text="Start",
            command=self.start
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            controls,
            text="Pause",
            command=self.pause
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            controls,
            text="Reset",
            command=self.reset
        ).pack(side=tk.LEFT, padx=5)

        #note. to  unpause. click pause again

        # -----------------------------
        # Speed to calculate the sorting
        # -----------------------------
        tk.Label(
            controls,
            text="ns:"
        ).pack(side=tk.LEFT, padx=(20, 5))

        self.ns = tk.Scale(
            controls,
            from_=1,
            to=100,
            orient=tk.HORIZONTAL,
            length=150
        )

        self.ns.set(50)
        self.ns.pack(side=tk.LEFT)

        row2 = tk.Frame(root) #new thing. to add our numbers. 
        row2.pack(pady=(0, 5))

        tk.Label(
            row2,
            text="Custom:"
        ).pack(side=tk.LEFT, padx=5)

        self.ent = tk.Entry(
            row2,
            width=50
        )

        self.ent.pack(side=tk.LEFT, padx=5)

        tk.Button(
            row2,
            text="Use Numbers",
            command=self.use_custom
        ).pack(side=tk.LEFT, padx=5)

        # Status to show ready or sort
        self.status = tk.Label(
            root,
            text="Ready to sort",
            font=("Arial", 12)
        )

        self.status.pack()

        #stats. to show running / sorting / pause / swaps and comparisions
        self.stats = tk.Label(
            root,
            text="Comparisons: 0    Swaps: 0",
            font=("Arial", 10)
        )

        self.stats.pack(pady=5)

        #for poping window which will be used to show grapghs
        self.canvas = tk.Canvas(
            root,
            width=960,
            height=580,
            bg="white"
        )

        self.canvas.pack()

        # sreate first array
        self.randomize() #runs the line 

    #this where random library gets used to make random numbers. 2 digits only

    def randomize(self):

        if self.running:
            return

        self.values = [
            random.randint(10, 100)
            for _ in range(25)
        ]

        self.comparisons = 0
        self.swaps = 0

        self.status.config(text="Ready")

        self.update_stats()
        self.draw_bars()

    def use_custom(self): #new thing to add our numbers

        if self.running:
            return

        txt = self.ent.get()

        raw = txt.replace(",", " ").split()

        v = []

        for r in raw:

            try:

                v.append(int(r))

            except ValueError:

                pass

        if not v:

            self.status.config(text="Bad input, try again")
            return

        self.values = v

        self.comparisons = 0
        self.swaps = 0

        self.status.config(text="Ready")

        self.update_stats()
        self.draw_bars()

    # this belows will reset everything, which will reset including the number positions only not the numbers. just positions and current stats. 
    def reset(self):

        self.running = False
        self.paused = False

        self.generator = None

        self.values = [
            random.randint(10, 100)
            for _ in range(25)
        ]

        self.comparisons = 0
        self.swaps = 0

        self.status.config(text="Ready")

        self.update_stats()
        self.draw_bars()

    #starting. will show options which algo to run

    def start(self):

        if self.running:
            return

        self.running = True
        self.paused = False

        self.comparisons = 0
        self.swaps = 0

        algorithm = self.algorithm.get()

        if algorithm == "Bubble Sort":

            self.generator = self.b_sort()

        elif algorithm == "Selection Sort":

            self.generator = self.s_sort()

        elif algorithm == "Quick Sort":

            self.generator = self.quick_sort()

        self.status.config(
            text="Sorting..."
        )

        self.animate()

    #pause button. (to unpause, click pause button again in that window)

    def pause(self):

        if not self.running:
            return

        self.paused = not self.paused
        # this below change that stats from sorting to paused. 
        if self.paused:

            self.status.config(
                text="Paused" 
            )

        else:

            self.status.config(
                text="Sorting..."
            )

            self.animate()

    #animations. like colors. runs. etc. (it also shows bar being changed positions) COOL THINGSSSSSSS

    def animate(self):

        if not self.running:
            return

        if self.paused:
            return

        try:

            event = next(self.generator)

            active = event[0]
            s_indice = event[1] 
            pivot = event[2]

            self.draw_bars(
                active,
                s_indice,
                pivot
            )

            self.update_stats()

            delay = self.get_delay()

            self.root.after(
                delay,
                self.animate
            )

        except StopIteration:

            self.running = False

            self.status.config(
                text="Sorting Complete!"
            )

            self.draw_bars(
                s_indice=set(
                    range(len(self.values))
                )
            )
    #to see properly who green and red is working
    def get_delay(self):

        # slider 1 = slow
        # slider 100 = fast

        ns = self.ns.get()

        return max(
            5,
            505 - (ns * 5)
        )

    #graphs to show bars graphs

    def draw_bars(
        self,
        active=None,
        s_indice=None,
        pivot=None
    ):

        self.canvas.delete("all")

        if not self.values:
            return

        canvas_w = 960
        canvas_h = 580

        n_bar = len(self.values)

        bar_w = canvas_w / n_bar

        max_value = max(self.values)

        active = active or set()
        s_indice = s_indice or set()

        for i, value in enumerate(self.values):

            #bar height setting are below

            bar_h = (
                value / max_value
            ) * 480

            x1 = (
                i * bar_w
                + 2
            )

            x2 = (
                (i + 1) * bar_w
                - 2
            )

            y1 = (
                canvas_h
                - bar_h
                - 50
            )

            y2 = (
                canvas_h
                - 50
            )

            #color for bars. purple is very rare to see

            color = "#3498DB"

            # Sorted
            if i in s_indice:
                color = "#2ECC71"

            # Currently compared
            if i in active:
                color = "#E74C3C"

            # Pivot
            if pivot == i:
                color = "#9B59B6"

            #creats bar using shape of rectangle

            self.canvas.create_rectangle(
                x1,
                y1,
                x2,
                y2,
                fill=color,
                outline=""
            )

            #shows numbers. and text

            self.canvas.create_text(
                (x1 + x2) / 2,
                canvas_h - 25,
                text=str(value),
                font=("Arial", 9)
            )

    #stats. how many swaps, changes in position, how many comparisions

    def update_stats(self):

        self.stats.config(
            text=(
                f"Comparisons: {self.comparisons}"
                f"    "
                f"Swaps: {self.swaps}"
            )
        )
    #bubble sorting thing. from below
    def b_sort(self):

        n = len(self.values)

        s_indice = set()

        for i in range(n - 1, 0, -1):

            swapped = False

            for j in range(i):

                #compares to bar at once. not multiple bars

                self.comparisons += 1

                yield (
                    {j, j + 1},
                    s_indice,
                    None
                )

                #this below will change the positions

                if self.values[j] > self.values[j + 1]:

                    self.values[j], self.values[j + 1] = (
                        self.values[j + 1],
                        self.values[j]
                    )

                    self.swaps += 1

                    swapped = True

                    # Show swap
                    yield (
                        {j, j + 1},
                        s_indice,
                        None
                    )

            s_indice.add(i)

            if not swapped:
                break

        s_indice.update(
            range(n)
        )

        yield (
            set(),
            s_indice,
            None
        )

    #selection sorts starts from here

    def s_sort(self):

        n = len(self.values)

        s_indice = set()

        for i in range(n):

            min = i

            for j in range(i + 1, n):

                self.comparisons += 1

                # Show comparison
                yield (
                    {min, j},
                    s_indice,
                    None
                )

                if self.values[j] < self.values[min]:

                    min = j

                    yield (
                        {min, j},
                        s_indice,
                        None
                    )
            #this below will change the position with the lowest. like x in positon y if x>y
            if min != i:

                self.values[i], self.values[min] = (
                    self.values[min],
                    self.values[i]
                )

                self.swaps += 1

                yield (
                    {i, min},
                    s_indice,
                    None
                )

            s_indice.add(i)

        s_indice.update(
            range(n)
        )

        yield (
            set(),
            s_indice,
            None
        )
    #quick sorting starts from here til last
    def quick_sort(self):

        s_indice = set()

        yield from self.q_sort_d(
            0,
            len(self.values) - 1,
            s_indice
        )

        s_indice.update(
            range(len(self.values))
        )

        yield (
            set(),
            s_indice,
            None
        )
    #this is makes divisions. like left and right. and the middle as one element only
    def q_sort_d(
        self,
        low,
        high,
        s_indice
    ):

        if low > high:
            return

        if low == high:

            s_indice.add(low)

            yield (
                set(),
                s_indice,
                None
            )

            return

        pivot_index = yield from self.division(
            low,
            high,
            s_indice
        )

        s_indice.add(
            pivot_index
        )

        yield (
            set(),
            s_indice,
            pivot_index
        )

        # Left side
        yield from self.q_sort_d(
            low,
            pivot_index - 1,
            s_indice
        )

        # Right side
        yield from self.q_sort_d(
            pivot_index + 1,
            high,
            s_indice
        )
    #from here. (need pivouting and deviding)
    def division(
        self,
        low,
        high,
        s_indice
    ):

        p_value = self.values[high]

        i = low #always considers as a lowest at first. later got changed with another lower value

        for j in range(low, high):

            self.comparisons += 1

            # Show comparison with pivot 
            yield (
                {j, high},
                s_indice,
                high
            )

            if self.values[j] < p_value:

                if i != j:

                    self.values[i], self.values[j] = (
                        self.values[j],
                        self.values[i]
                    )

                    self.swaps += 1

                    yield (
                        {i, j},
                        s_indice,
                        high
                    )

                i += 1
# Put pivot into correct position(only for def line in 570, quick sorting only)
        if i != high:

            self.values[i], self.values[high] = (
                self.values[high],
                self.values[i]
            )

            self.swaps += 1

            yield (
                {i, high},
                s_indice,
                i
            )

        return i


# to make the whole class run. IMPORTANT
if __name__ == "__main__":

    root = tk.Tk()

    app = something(root)

    root.mainloop()