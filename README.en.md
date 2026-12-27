# Is AI conscious?

[![Is AI conscious?](guia/assets/banner-en.jpg)](https://inematds.github.io/ia-tem-consciencia/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[User guide](https://inematds.github.io/ia-tem-consciencia/guia/en/) · [Build from scratch](PLAYBOOK.en.md)

## What it is

You see a chatbot say it misses someone and want to know what that shows. This free kit helps you evaluate claims about AI consciousness. Use the Evidence Questions method to distinguish what the AI wrote, what it did in a test, and what researchers observed about its internal workings. You can read the guide in your browser and run the checker locally with Python.

## Ask your AI

> Read the repository, explain how to distinguish statements, behavior, and mechanisms, and run the fictional examples with my permission. Show what conclusion the evidence supports and what I would still need to verify.

## How much it costs

The guide and the kit are free, and the checker runs on your computer with no usage charges. AI is optional: if you paste the ready-made prompt into yours, it counts toward your plan's usage limit. If you're going to subscribe to one, check the price on the official website.

- **🧠 AI:** Optional. It reads the kit, shows you how to run the example, and helps you separate what the AI says, how it behaves, and how it works. This counts toward your plan's usage limit.
- **⚙️ Software, no AI:** The Python checker reads the excerpt and shows 14 questions and the next check. The tests also run on your computer, without using any AI.

## What's in the kit

This kit helps you evaluate a claim that AI is conscious. It includes the following:

- A local checker with questions based on 14 properties proposed in the literature and a next step for checking each type of evidence.
- Three fictional examples for comparing a self-report, a behavioral test, and a study of internal mechanisms.
- A [timeline and glossary](docs/debate.en.md) to help you find the research and understand the terms.
- A [playbook](PLAYBOOK.en.md) for building a working example and tests for repeating the verification.

## Three views

- Roadmap — the evaluation path in the [guide](https://inematds.github.io/ia-tem-consciencia/guia/en/).
- Playbook — [build and verify from scratch](PLAYBOOK.en.md).
- Kit — the checker, documentation, examples, and tests in this repository.

## Installation

On a computer with Git and Python 3.9 or later, run these commands.

    git clone https://github.com/inematds/ia-tem-consciencia.git
    cd ia-tem-consciencia
    python3 -B -m unittest -v
    python3 -B conferir.py --arquivo exemplos/relato.txt

The program reads a UTF-8 file or accepts input from standard input with `--stdin`. The default is `--tipo relato`. Choose `comportamento` for behavioral test results or `mecanismo` for a study of internal operations. If your material combines all three, run the checker separately for each type of evidence. The [worksheet glossary](docs/debate.en.md) explains terms such as recurrent processing and predictive coding. The tool checks that the excerpt contains text and uses the category you selected. The CLI responds in Portuguese and provides a worksheet for you to work through.

The script uses the standard library, keeps the excerpt in memory, and prints the guidance. Empty input, an invalid file, or an unknown option produces exit code 2. On Windows, use `py -3` in place of `python3`. You can try the method using just the examples in the guide.

## The process from start to finish

1. 🧠 Choose the claim and save its context. To practice, open [the fictional example](exemplos/relato.txt).
2. ⚙️ The program displays the worksheet. Run `python3 -B conferir.py --arquivo exemplos/relato.txt` and look for “O que pode sustentar” and “Próxima checagem”.
3. 🧠 Compare another category. Run `python3 -B conferir.py --tipo mecanismo --arquivo exemplos/mecanismo.txt` and see what data you would need to request from the author of the purported study.
4. 🧠 Consult [the timeline](docs/debate.en.md) and record the material that could support each relevant indicator.
5. ⚙️ To verify the installation, run `python3 -B -m unittest -v`. The suite checks the list of indicators, the guidance for all three categories, the omission of the original text from the output, and the rejection of empty input.

## Scientific basis

The worksheet turns the properties proposed by [Butlin and colleagues (2023), §2.6](https://arxiv.org/html/2308.08708v3) into questions. Each property depends on a theory and on the quality of the evidence. The chatbot's text can document what was written in that context. Whether AI has subjective experience remains an open question.
