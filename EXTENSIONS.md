# Selected extension: command menu

The menu routes `/help`, `/history`, `/reset`, and `/name` before conversational rules. `/history` opens the existing analyser, `/name` reads the current name, and `/reset` forgets it without deleting the transcript. Unknown slash commands return guidance.

Reason for choosing it: [Explain your own reason.] A simple option is that commands make features discoverable without extra libraries.

Testing: automated tests check help, name, reset, unknown commands, ordinary input and empty history. The reference build also passed a scripted end-to-end menu test with saved history. See TEST_RESULTS.md.

Measured result: four supported slash commands. Performance and usability not measured.

What I learned: [Write your own reflection after running it.]

Limitations: no GUI, slash commands appear in user transcript counts, names are local to a session unless loaded, and history uses a terminal menu.
