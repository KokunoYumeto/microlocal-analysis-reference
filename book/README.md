# The LaTeX source of the finished book

- *Distributions*: `DISTRIBUTIONS.tex`
  ([PDF](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/latest/download/DISTRIBUTIONS.pdf));
- `book.sty`: the layout.

The book is one file, bibliography included. To typeset it, run

```
pdflatex DISTRIBUTIONS
pdflatex DISTRIBUTIONS
makeindex DISTRIBUTIONS
pdflatex DISTRIBUTIONS
pdflatex DISTRIBUTIONS
```

The four characters in the margin beside a statement (`\tagat{012K}`) are its permanent tag. Its page on the web is
`https://kokunoyumeto.github.io/microlocal-analysis-reference/t/012K/`.

The text was written by an AI system, Claude Opus 5.6 (Anthropic) at effort max. A second run of the same model has derived all proofs again. No mathematician has
checked it. If you find a mistake, please [open an issue](https://github.com/KokunoYumeto/microlocal-analysis-reference/issues).

Any rights we hold in this book are dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/): copy it, change it, translate it, print it.
