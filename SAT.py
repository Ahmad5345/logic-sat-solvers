import random
from display import display_sudoku_solution # Import function to display Sudoku solution

class SAT:
    def __init__(self, filename):
        self.filename = filename  # File containing the SAT problem in CNF format
        self.fixed = {}  # Dictionary for fixed variable assignments
        _ = self.inital()  # Read problem and initialize variables
        self.variables = _[1]  # All variables involved in the problem
        self.problem = _[0]  # List of clauses representing the SAT problem
        self.unsatisfied_clauses = []  # Clauses not currently satisfied
        self.node = 0  # Counter for nodes visited during the search

    def inital(self):
        print(self.filename)
        variables = {}
        problem = []
        f = open(self.filename, "r")
        for line in f:
            s = line.split()
            clause = []
            length = len(s)
            for i in s:
                if i[0] == '-':
                    j = i[1:]
                    if length == 1:
                        self.fixed[j] = 0   # Fix variable to 0 if unit negation
                else:
                    j = i
                    if length == 1:
                        self.fixed[j] = 1   # Fix variable to 1
                if j not in variables:
                    variables[j] = 0
                clause.append(i)
            problem.append(clause)
        return problem, variables

    def randomize(self, optimize, seed, randomize_flag):
        random.seed(seed)

        if randomize_flag:
            for i in self.variables:
                self.variables[i] = random.randint(0, 1)  # Randomly assign truth values
        if optimize:
            for j in self.variables:
                if j in self.fixed:
                    self.variables[j] = self.fixed[j]  # Apply fixed values if optimized

    def count_clause_satisfied(self, update=False):
        self.unsatisfied_clauses = []  # Reset the list of unsatisfied clauses
        total = len(self.problem)  # Total number of clauses
        count = 0 # Number of satisfied clauses
        for clause in self.problem:
            flag = False
            variable_count = 0
            for variable in clause:
                variable_count = variable_count + 1
                if variable[0] == '-':
                    if self.variables[variable[1:]] == 0:
                        flag = True  # Clause satisfied if any literal is true
                        break
                else:
                    if self.variables[variable] == 1:
                        flag = True
                        break
            if flag:  # Clause satisfied
                count = count + 1
            else:
                if update:
                    self.unsatisfied_clauses.append(clause)  # Track unsatisfied clauses
        return count/total # return percentage clauses satisfied

    def GSAT(self, max_tries=1, max_flips=100000, threshold=0.9, optimize=False, randomize_flag=False, seed=1):
        print("Running GSAT:")
        for i in range(max_tries):
            self.randomize(optimize, seed, randomize_flag)
            for j in range(max_flips):
                self.node += 1  # Increment node counter
                if self.count_clause_satisfied() == 1:  # If all clauses satisfied
                    print(f"Number of nodes visited: {self.node}")
                    display_sudoku_solution(self.generate_sol())  # Display solution
                    return True
                if random.random() > threshold:
                    r_key = random.choice(list(self.variables.keys()))
                    self.variables[r_key] ^= 1  # Flip the variable
                    continue
                max_percent = 0
                index = []
                for k in self.variables:
                    self.variables[k] ^= 1 # xor means to switch
                    count = self.count_clause_satisfied()
                    if count > max_percent: # change max if there is a bigger
                        index = []
                        max_percent = count
                    if count == max_percent: # update max variable list
                        index.append(k)
                    self.variables[k] ^= 1 # unswitch
                rand = random.choice(index)
                self.variables[rand] ^= 1 # switch the max variable
        print("No solution Found")
        print(f"Number of nodes visited: {self.node}")
        return False

    def assignment(self, key):
        if key[0] == '-':
            key = key[1:]
        if key not in self.fixed:
            return key
        else:
            return ""


    def WalkSAT(self, max_tries=1, max_flips=100000, threshold=0.9, optimize=False, randomize_flag=False, seed=1, sudoku=True):
        print("Running WalkSAT:")
        for i in range(max_tries):
            self.randomize(optimize, seed, randomize_flag)
            for j in range(max_flips):
                self.node +=1
                if self.count_clause_satisfied(True) == 1:
                    print(f"Number of nodes visited: {self.node}")
                    if sudoku:
                        display_sudoku_solution(self.generate_sol())
                    return True
                unsatisfied_clause = random.choice(self.unsatisfied_clauses) # pick a random unsatisfied clause
                random_number = random.random()
                if random_number > threshold:
                    r_key = self.assignment(random.choice(unsatisfied_clause)) # pick a random variable from the unsatisfied clause
                    while r_key == "":
                        r_key = self.assignment(random.choice(unsatisfied_clause)) # keep picking a random variable until we pic one that is not from the fixed variables
                    self.variables[r_key] = self.variables[r_key] ^ 1
                    continue
                max_percent = 0
                index = []
                for var in unsatisfied_clause: # remove the negation to get the varaible
                    if var[0] == "-":
                        k = var[1:]
                    else:
                        k = var
                    if k not in self.fixed or optimize == False: # do not pick a variable that is fixed if optimization is on
                        self.variables[k] = self.variables[k] ^ 1 # switch a varaible
                        count = self.count_clause_satisfied()
                        if count > max_percent:
                            index = []
                            max_percent = count
                        if count == max_percent:
                            index.append(k)
                        self.variables[k] = self.variables[k] ^ 1
                rand = random.choice(index) # randomly choose one of the varaibles from one of the most clause safisfying varaibles
                self.variables[rand] = self.variables[rand] ^ 1
        print("No solution Found")
        print(f"Number of nodes visited: {self.node}")
        return False

    def generate_sol(self):
        file = self.filename[:-3] + "sol"
        f = open(file, "w")
        for i in self.variables:
            if self.variables[i] == 1:
                f.write(str(i) + "\n")
        return file







