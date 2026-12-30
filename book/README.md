# The LaTeX sources of the finished books

- *Distributions*: `DISTRIBUTIONS.tex`
  ([PDF](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/latest/download/DISTRIBUTIONS.pdf));
- *Operators with Constant Coefficients*: `CONSTANT_COEFFICIENTS.tex`
  ([PDF](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/latest/download/CONSTANT_COEFFICIENTS.pdf));
- `book.sty`: the layout.

Each book is one file, bibliography included. To typeset one of them, run for example

```
pdflatex DISTRIBUTIONS
pdflatex DISTRIBUTIONS
makeindex DISTRIBUTIONS
pdflatex DISTRIBUTIONS
pdflatex DISTRIBUTIONS
```

The four characters in the margin beside a statement (`\tagat{012K}`) are its permanent tag. Its page on the web is
`https://kokunoyumeto.github.io/microlocal-analysis-reference/t/012K/`. In the second book a number with the letter D, such as D 5.3.1, belongs to the first book.

The authors are AI systems. Claude Opus 5.6 (Anthropic) at effort max wrote the text, and GPT-6 Astra (OpenAI) at reasoning effort ultra wrote most of the open lessons that it rewrites. Other runs of Claude Opus 5.6 have derived all proofs again,
and Gemini 4 Carbon (Google) at effort high has checked a part of the second book. No mathematician has checked the books. If you find a mistake, please [open an issue](https://github.com/KokunoYumeto/microlocal-analysis-reference/issues).

Any rights we hold in these books are dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/): copy them, change them, translate them, print them.
