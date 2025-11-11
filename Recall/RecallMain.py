from Recall import ResNatATLFwithRecall
import multiprocessing

def algorithm():
    model = 'C:\\Users\\utente\\Desktop\\Lavoro\\KR\\ResNatATLF\\ActionsResourceModel.txt'
    formula = 'C:\\Users\\utente\\Desktop\\Lavoro\\KR\\ResNatATLF\\formula.txt'

    #main function
    result = ResNatATLFwithRecall.model_checking(formula, model)
    print(result)


if __name__ == "__main__":
    process = multiprocessing.Process(target=algorithm)
    process.start()
    process.join(timeout=7200)  # Set timeout for tests to 7200 seconds (2 hours)

    if process.is_alive():
        print("The execution is still going after 2 hours....Terminating....Time is up! No solution found!")
        process.terminate()
        process.join()