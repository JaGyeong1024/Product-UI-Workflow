# Implementation standard (IMP-01 to IMP-10)

What the code of a work screen has to do so that the screen stays fast and correct with real data, and so that the next change does not break it.

General code quality is left to the project's own tools: the type checker, the linter, the test runner and the build. IMP-01 makes them pass. The other nine checks cover what those tools do not catch and what generated code for work screens most often gets wrong: data fetched in many places, state kept twice, lists that work with ten rows, requests that race, a blank screen after one failed panel, and tests that pass whether or not the feature works.

The checks are written for a web stack. `stack-adaptation.md` gives the matching mechanisms on other platforms.

Contents: running the checks · IMP-01 to IMP-10

## Running the checks

Find the project's commands before changing anything: the scripts in `package.json`, a `Makefile`, the CI configuration, the README. Use the data sets in `docs/ux/06-test-plan.md`: the realistic maximum and the failures. Record each command, what it printed, and the date. A measurement names the machine, the browser and the data set, because a time without them cannot be compared with the next one.

## Checks

### IMP-01 The project's own checks pass
- Applies when: always.
- Build: run the type check, the linter, the tests and the production build, and fix what they report. If the project has no type check or no linter, propose adding one to the developer; do not add it unasked.
- Check: all four finish without errors on the current code.
- Evidence: the commands and the last lines of their output.
- Do not: get to green by disabling a rule, adding an ignore comment, loosening a type to `any`, skipping a test or deleting an assertion. That is integrity blocker IB-5.

### IMP-02 Server data goes through one layer
- Applies when: the screen reads or writes data on a server.
- Build: fetch, cache and update server data through the project's data-fetching library, or through one module if there is none. Give every query its loading, error and empty handling there. Validate or type responses where they enter the client, so that a missing or null field is handled at one place. Do not copy server data into local component state.
- Check: search the source for request calls outside the data layer; there are none. Each query used by the core screen shows the designed loading, error and empty states when the response is delayed, fails or is empty.
- Evidence: the search and its result; the three states observed per query.
- Do not: fetch inside an effect in each component that needs the data.

### IMP-03 Each piece of state lives in one place
- Applies when: always.
- Build: keep what defines the view (filters, sorting, page, tab, selected record) in the URL. Keep data on the server and read it through IMP-02. Keep only transient interface state (an open menu, an unsaved draft) in the component. Compute derived values; do not store them.
- Check: set filters, sort and select a record, then reload and open the URL in a second window: the same view appears. Change a record in one place; every place that shows it changes.
- Evidence: the URL and what the second window showed.
- Do not: mirror the URL or the server data in a global store and keep the two in step by hand.

### IMP-04 Lists and tables hold at real scale
- Applies when: the screen shows a list, table or chart whose size depends on the data.
- Build: paginate or virtualize. Sort, filter and search on the server once the full set is larger than the client should hold. Give rows stable keys. Reserve space for content that arrives later, so that the layout does not shift.
- Check: load the maximum data set. Measure the time until the list can be used, the response time of the frequent actions (sort, filter, select, open), and scrolling. Compare with the response-time targets in the requirements (COG-12).
- Evidence: the measured times with machine, browser and data set.
- Do not: test with the sample rows the screen was built with and report the result as real scale.

### IMP-05 Requests behave under fast input and a slow network
- Applies when: the screen sends requests in response to typing, clicking or filtering.
- Build: debounce search input. Cancel a request that a newer one replaces, or ignore its response, so that an older answer cannot overwrite a newer one. Make a submit send one request however often it is clicked. Roll back an optimistic update when the server refuses it, with a message.
- Check: throttle the network. Type quickly into the search and change filters in quick succession; the final result matches the final input. Double-click every submit; one request is sent. Make the server refuse an optimistic update; the old value returns with a message.
- Evidence: the network log for each of the three.
- Do not: disable the button as the only protection against a double submit; the request layer has to hold as well.

### IMP-06 Only what a screen needs is loaded
- Applies when: always.
- Build: split the code by route, and load heavy parts (charts, editors, data grids, date libraries) only where they are used. Use the component and utility libraries the project already has; a new dependency needs a reason in `docs/ux/decisions.md`. Write a size or load-time budget into the non-functional requirements when the brief names slow machines or networks.
- Check: build for production and read the bundle report. Name the largest chunks and what is in them. No library is included twice in different versions, and no second library does the job of one already present. Measure the load of the core screen.
- Evidence: the build output or bundle report; the load measurement.
- Do not: quote the Core Web Vitals thresholds (largest contentful paint within 2.5 s, interaction to next paint within 200 ms, layout shift below 0.1) as requirements of this skill. They are Google's thresholds for public pages measured in the field. They are a useful reference when the project has no budget of its own, and a lab measurement is labeled as one.

### IMP-07 One component per job, and nothing twice
- Applies when: always.
- Build: let a screen file compose components, and give each component one job. Build the table, the form field and the dialog once and reuse them. Format dates, numbers and money in one module that uses the platform's locale APIs. Delete what a generation step left behind: unused files, unused exports, commented-out code, sample data in shipped views.
- Check: search for near-copies (two table components, two date formatters, the same fetch written twice); list what the search finds. Open the three largest component files and name each one's job in one sentence.
- Evidence: the searches and their results; the three files with their sizes.
- Do not: split files to reach a line count. The test is whether a change to one behavior touches one place.

### IMP-08 A failure stays where it happened and can be seen
- Applies when: always.
- Build: put an error boundary around each region that loads on its own, so that one failed panel shows its error state and the rest of the screen keeps working. Send caught errors to the project's logging or reporting. Leave no empty catch block.
- Check: make one panel's request fail and one component throw. The region shows its designed error state with a retry, the rest of the screen works, and the error appears in the log. The browser console shows no errors during the core flow.
- Evidence: the screenshot of the failed region; the log line; the console output of the core flow.
- Do not: catch an error and show nothing.

### IMP-09 Tests that fail when the feature breaks
- Applies when: always.
- Build: write at least one end-to-end test that performs the core flow against the running app, and tests for each designed state of the core screen (empty, loading, error, permission denied). Find elements the way a user does: by role and accessible name, not by CSS class or test-only ID where a name exists. Assert what the user would see.
- Check: run the tests. Then break the feature on purpose once (return an error from the handler, remove the primary button) and run them again; the tests for that feature fail. Restore the code. SKILL.md says under "Results and evidence" when such a temporary change may be made.
- Evidence: both test runs.
- Do not: count a snapshot of the markup, or a test that mocks the unit it tests, as coverage of behavior.

### IMP-10 Nothing unsafe reaches the client
- Applies when: always.
- Build: keep secrets and keys on the server. Render text that users or other systems supplied as text, never as HTML. Enforce every permission on the server; hiding a button is not a permission. Keep personal data out of URLs, logs and analytics events.
- Check: search the built client files for keys and tokens. Enter markup and script text into every free-text field and see it displayed as text. Call a forbidden action directly with a role that may not perform it; the server refuses.
- Evidence: the search; the rendered input; the refused request.
- Do not: treat a check in the client as protection.
