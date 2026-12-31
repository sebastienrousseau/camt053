# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""What the manual pages say that the parsers do not know.

``scripts/gen_cli_docs.py`` puts this beside the options and commands it
reads from each program's own parser. Every example here has been run.
"""

from __future__ import annotations

from dataclasses import dataclass

Terms = tuple[tuple[str, str], ...]


@dataclass(frozen=True)
class Page:
    """The hand-written part of one program's manual page."""

    program: str
    summary: str
    parser: str
    description: tuple[str, ...]
    exit_status: Terms
    examples: Terms
    see_also: tuple[str, ...]
    environment: Terms = ()
    files: Terms = ()


REPOSITORY = "https://github.com/sebastienrousseau/camt053"

PAGES = (
    Page(
        program="camt053",
        summary="read ISO 20022 bank statements and reverse returned entries",
        parser="camt053.__main__:main",
        description=(
            "camt053 reads ISO 20022 cash-management messages: statements "
            "(camt.053), account reports (camt.052) and debit or credit "
            "notifications (camt.054). It lists their entries, checks them "
            "against the official schemas, and writes the entries that "
            "reverse a returned payment.",
            "Where a command takes --input, a single dash reads the "
            "statement from the standard input. The commands work on local "
            "files and use no network.",
        ),
        exit_status=(
            ("0", "The command did what was asked."),
            (
                "1",
                "The file could not be read or parsed, the document or "
                "identifier is not valid, the statement is not CBPR+ ready, "
                "or the reversal failed.",
            ),
            ("2", "The options are wrong or one is missing."),
        ),
        examples=(
            (
                "List the entries returned because the account is closed:",
                "camt053 entries -i statement.xml -r AC04",
            ),
            (
                "Write the entries that reverse them, then check the result:",
                "camt053 reverse -i statement.xml -r AC04 -o reversal.xml\n"
                "camt053 validate -i reversal.xml",
            ),
            (
                "Export every entry as CSV:",
                "camt053 entries -i statement.xml --export csv -o entries.csv",
            ),
            (
                "Read a statement from the standard input:",
                "camt053 parse -i - < statement.xml",
            ),
            (
                "Check an account number:",
                "camt053 validate-id -k iban -v GB29NWBK60161331926819",
            ),
        ),
        see_also=("The manual: https://docs.camt053.com/",),
    ),
)
