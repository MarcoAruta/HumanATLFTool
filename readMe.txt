Welcome to the Tool Guide:

This guide teaches the user how to use both memoryless and recall-based HumanATL[F] tools. Download and extract the project from the zip file and follow the steps carefully to execute them correctly.

HOW TO SUCCESSFULLY RUN YOUR CODE
Preliminary Step: DOWNLOAD ALL NECESSARY LIBRARIES

The user should download a project version (between memoryless and recall-based), extract the main folder and execute the project in a Python environment that supports some existing libraries used in it, such as NumPy, BinaryTree, etc. Download them if they are not already installed.

1.1: INPUT FILES

Firstly, to start, you will need two .txt files representing both the model and the formula. You can find both of them inside the main folder as ActionsResourceModel.txt and formula.txt.

We strongly recommend you to begin with these files to understand the whole process, and then customize them as you desire.

To successfully run the entire project, you will need to modify the following paths:

    model = 'C:\\Users\\utente\\Desktop\\Lavoro\\AAAI\\HumanATLF\\ActionsResourceModel.txt'
    formula = 'C:\\Users\\utente\\Desktop\\Lavoro\\AAAI\\HumanATLF\\formula.txt'

These can be found inside the main.py file and must be replaced with the absolute paths of the files.

The use of a model like the that we used here, is to align our inputs with the external VITAMIN tool, where this implementation lays and survives.  Here, we added the Resource bound  specified directly within the model instead of being embedded in the logical formula for efficiency and modularity purposes.  By decoupling the resource constraint from the logical syntax, the same formula can be reused across multiple models with varying resource budgets, enabling more flexible experimentation and testing. Additionally, the Actions_Costs_from_Transition matrix is introduced to precisely model the cost of agent actions in context-dependent transitions, which allows for fine-grained control over the resource consumption during execution. This structure supports a cleaner separation of concerns: the logic focuses on what should be satisfied, while the model encodes how the system behaves under resource and cost constraints.

1.2: MAIN.PY

If you followed the instructions in section 1.1, you will be able to launch the program by running the main.py file, for both memoryless or recall projects.

HOW TO READ RESULTS
We provide a lot of visual outputs to help you understand the whole process, from the input formula to the formula tree building for our parsed formula (read the paper for theoretical background).

Here is an example of how a solution is outputted:

"Satisfiability degree for each state:
  s0: 0.3
  s1: 0.3
  s2: 0.3
  s3: 1.0
  s4: 1.0
  s5: 0.7
  s6: 1.0
  s7: 0.7
  s8: 0.7
  s9: 1.0

Initial state 's0' → 0.3
False, the initial state has never been completely satisfied!
Elapsed time is 0.1601424217224121 seconds.
{'Satisfiability': False, 'Complexity Bound': 1}"

The research of the solution aligns with the theoretical considerations made it into our paper.

We strongly advise to test the code with smaller instances of k, since, fo scenarios where no solution exists, it will produce every single strategy for all agents involved. If you executed this case, take a break, and let the computer work on it, as you have to wait a little bit :)

HOW TO MODIFY INPUT FILES
3.1: FORMULA ALTERATION

To modify a formula, follow the following syntax rules. You can choose between X, G, F, and U temporal operators.

Here are some examples:

<{1},2>Xa

Note: Here’s how the formula is structured: <{1}, 2>Xa -> {1} is the coalition, 2 is the complexity bound, and the term outside the angular brackets is your formula. The NOT operator is written using "!" for simplicity, so you can adopt this notation if you want (same goes for && as AND and || as OR).

3.2: MODEL ALTERATION

To modify the model, if you want to add a state, you have to add a new row and a new column to the transition matrix (Transition), placing the idle element in the new diagonal position. Then you have to add an extra row to the label matrix (Labelling), and also add the new state name in the name_state position. Same thing is valid for actions_costs matrix, but using integer values. 

Please Note: Transition matrix and actions_costs matrix have to have the same dimensions! As they are related to each other as specified before!!


3.3: TOTAL AGENTS ALTERATION

It is also possible (inside the exampleModel file) to define the total number of agents in the model. To add an agent, increase this number by one and add a unique set of actions for the new agent. These actions should also be reported in the Transition Matrix at the agent's new position. For example, if you add an extra agent and now have four agents in the coalition, it is mandatory to adjust all the matrix elements (apart from 0s) by adding a fourth character that matches one of the new agent's actions. For instance, the initial element ADF would become ADFZ.

Conversely, you can reduce the number of agents by subtracting from the total number of agents and removing the corresponding characters from the Transition Matrix that match the removed agent's actions.

3.4: ATOMIC PROPOSITION ALTERATION

To add a new atomic proposition, modify the atomic propositions row inside the exampleModel file. Additionally, add a new column to the Labelling Matrix, placing 1's in the states where you want the proposition to hold (for example, for the first row (s1), your column will have a 1) and 0 elsewhere.

On the other hand, you can reduce the number of atomic propositions by removing it from atomic_propositions and deleting its corresponding column in the Labelling Matrix.

3.5: OTHER CONSIDERATIONS

Some testing functions (such as randomizeFormula) have been left for the user to facilitate these adjustments.

3.5: OTHER CONSIDERATIONS

Some testing functions (such as randomizeFormula) have been left for the user to facilitate these adjustments.

For instance, to use randomizeFormula, go to the function initialize() inside the strategies.py file and look for the Testing commented section. Remember to modify the path, also adding your final destination for the formula that will be generated (this file can be empty at the beginning).

Drone model using actions resources and a formula are included in the main folder to facilitate our tool usage.

Thanks!