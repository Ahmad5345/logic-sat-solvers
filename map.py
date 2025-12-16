import turtle
import random
import math
import time

class map:
    def __init__(self):
        # Define possible colors for each region
        self.colors = ['Red', 'Green', 'Blue']

        # Define neighboring regions (constraints)
        self.neighbors = {
            'WA': ['NT', 'SA'],
            'NT': ['WA', 'SA', 'Q'],
            'SA': ['WA', 'NT', 'Q', 'NSW', 'V'],
            'Q': ['NT', 'SA', 'NSW'],
            'NSW': ['SA', 'Q', 'V'],
            'V': ['SA', 'NSW'],
            'T': []  # Tasmania has no neighboring regions on this map
        }
        self.filename = "Australia.cnf"
        self.solution = {}

    def draw_graph(self, sol):
        # Set up s
        self.solve(sol)
        s = turtle.Screen()
        s.setup(width=1000, height=900)
        s.setworldcoordinates(-500, -500, 500, 500)

        # Set up the turtle for drawing the graph
        t = turtle.Turtle()
        t.speed(0)
        t.hideturtle()

        # calculate the positon that each piece should be in for the least probaility of overalapping
        regions = list(self.neighbors.keys())
        number_of_regions = len(regions)
        radius = 400  # Radius of the circle
        positions = {}

        for i, region in enumerate(regions):
            angle = 2 * math.pi * i / number_of_regions  # Angle for each region
            x = radius * math.cos(angle)
            y = radius * math.sin(angle)
            positions[region] = (x, y)

        # Function to draw a node (region)
        def draw_node(region, position, color):
            t.penup()
            t.goto(position)
            t.pendown()
            t.dot(50, color)  # Draw a dot of size 50 with the specified color
            t.penup()
            t.goto(position[0], position[1] - 10)
            t.write(region, align="center", font=("Arial", 12, "normal"))

        # Function to draw an edge between two nodes
        def draw_edge(start, end):
            t.penup()
            t.goto(start)
            t.pendown()
            t.goto(end)

        # Draw the nodes
        for region, position in positions.items():
            if region in self.solution:  # Ensure region has a color in the solution
                color = self.solution[region]
                draw_node(region, position, color)

        # Draw the edges (connections between regions)
        for region, neighbors_list in self.neighbors.items():
            start_pos = positions[region]
            for neighbor in neighbors_list:
                if neighbor in positions:  # Ensure neighbor exists in positions
                    end_pos = positions[neighbor]
                    draw_edge(start_pos, end_pos)

        # Keep the window open until clicked on it
        s.exitonclick()

    # generate random places with a defined number of regions and colors associated with them
    def generate_large_csp(self, number_of_regions, number_of_colors, rand=1):
        # Define the domain of colors
        random.seed(rand)
        self.filename = "map_regions=" + str(number_of_regions) + "_colors=" + str(number_of_colors)
        colors = ["Red", "Blue", "Green", "Yellow", "Orange", "Purple", "Pink", "Cyan", "Magenta", "Black"]
        if number_of_colors > len(colors):
            print(f"error select less than {len(colors)} number of colors")
            exit(1)
        colors = colors[:number_of_colors]

        # Define neighbors programmatically (e.g., a grid structure)
        regions = [f"Region{i}" for i in range(1, number_of_regions + 1)]
        neighbors = {region: [] for region in regions}

        for i in range(number_of_regions):
            key = "Region" + str(i + 1)
            for j in range(number_of_colors - len(neighbors[key])):
                ran = "Region" + str(random.randint(1, number_of_regions))
                if len(neighbors[ran]) < number_of_colors and ran not in neighbors[key] and ran != key:
                    neighbors[key].append(ran)
                    neighbors[ran].append(key)
        self.colors = colors
        self.neighbors = neighbors

    # Helper function to create variable names for each region and color
    def var(self, region, color):
        return f"{region}_{color}"  # Use the first letter of the color (e.g., WA_R for WA Red)

    def get_problem(self):
        # Generate clauses
        clauses = []

        # 1. Each region must have exactly one color
        for region in self.neighbors:
            # At least one color
            clauses.append(" ".join(self.var(region, color) for color in self.colors))
            # At most one color (pairwise not clauses)
            for i in range(len(self.colors)):
                for j in range(i + 1, len(self.colors)):
                    clauses.append(f"-{self.var(region, self.colors[i])} -{self.var(region, self.colors[j])}")

        # 2. Adjacent regions must not have the same color
        for region, adjacent in self.neighbors.items():
            for neighbor in adjacent:
                for color in self.colors:
                    clauses.append(f"-{self.var(region, color)} -{self.var(neighbor, color)}")

        sat_problem = "\n".join(clauses)

        with open(self.filename, 'w') as file:
            print(sat_problem, file=file)
        return self.filename

    def solve(self, dictionary):
        # convert solution to a more readable form
        for i, j in dictionary.items():
           if j == 1:
               l = i.split('_')
               self.solution[l[0]] = l[-1]


