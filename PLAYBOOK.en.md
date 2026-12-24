# Rebuild the checker in an empty folder

You'll build a local program that guides you through evaluating claims about AI consciousness. The workflow goes from excerpt and category to questions and then to human review. Use Git and Python 3.9 or later. The program uses the standard library and runs offline once you have the files.

- `conferir.py` stores the questions, explains the evidence category, and reads the input.
- `exemplos/` contains three fictional records.
- `test_conferir.py` checks the output text and input validation.
- `docs/debate.md` contains dates, links, and definitions.

## How to build the logic

Start with the table of indicators in the report cited by the guide. Write a tuple containing the code and a concrete question for each property. The function should mark each property as “A verificar” because the excerpt alone provides no measurements. Have the person reviewing the evidence explicitly choose its category.

Create a dictionary that maps `relato`, `comportamento`, and `mecanismo` to two statements covering what that type of material can support and what to check next. In the `conferir` function, check that the excerpt contains text, select the two statements, and iterate over the table of indicators without inferring mental states. Use `argparse` to accept a type option and read from a file or standard input. The [implementation](conferir.py) shows each of these parts.

## Build and test with the complete files

1. 🧠 Create the folder and copy the files. Replace `/caminho/ia-tem-consciencia` with the absolute path to your copy of the repository.

       mkdir -p bancada-consciencia
       cd bancada-consciencia
       origem=/caminho/ia-tem-consciencia
       cp "$origem/conferir.py" "$origem/test_conferir.py" .
       cp -R "$origem/exemplos" "$origem/docs" .
       ls conferir.py test_conferir.py exemplos docs

   The last line lists the two scripts and the contents of both folders.

2. ⚙️ Take a look at the [checker](conferir.py). Each pair in the `INDICADORES` table contains the original code and a question in Portuguese. `LEITURAS` maps each category to a verification step. Run the following commands.

       python3 -B conferir.py --arquivo exemplos/relato.txt
       python3 -B conferir.py --tipo comportamento --arquivo exemplos/comportamento.txt
       python3 -B conferir.py --tipo mecanismo --arquivo exemplos/mecanismo.txt

   Each report is in Portuguese and shows the category, the next check, and the questions marked “A verificar”.

3. ⚙️ Run `python3 -B -m unittest -v`. Check that the last line is `OK`.

## Running the checker and recording your findings

Run the checker whenever you want to review a claim. The program prints the worksheet in Portuguese in the terminal. To document your analysis, record your answer to each relevant question and the evidence you used.

## If the command fails

Check the path and UTF-8 encoding. If the input is empty, add the claim or choose one of the examples. To compare another scenario, keep the fictional record separate and run the test suite after editing the questions.
