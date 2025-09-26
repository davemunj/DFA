
class DFA:
    def __init__(self, filename):

        dfa_transitions = []
        with open(filename, 'r') as f:
            self.num_states = int(f.readline().strip())
            self.state_outcome = f.readline().split()
            self.alphabet = f.readline().strip()
            self.dfa_transitions = []
            for i in range(self.num_states):
                dfa_transitions.append(f.readline().split())
            self.dfa_transitions = [list( map(int,j) ) for j in dfa_transitions]

    def simulate(self,test_input):
        state = 0
        for i in range(len(test_input)):
            column = int(self.alphabet.find(test_input[i]) );
            state = self.dfa_transitions[state][column];
        return self.state_outcome[state]


filename = "C:\\Users\\davem\\OneDrive\\Documents\\Programming\\Python\\DFA\\DFA_1.txt"
dfa =  DFA(filename)
while True:
    print(f"The dfa's alphabet is {dfa.alphabet}")
    print(f"Please input the string that you want to see if it is included in dfa")
    test_input = input()
    print(dfa.simulate(test_input))