"""Curated question bank for the optional offline evaluator."""
import random

def q(prompt, keywords, example, level="Intermediate"):
    return {"prompt": prompt, "keywords": keywords.split("|"), "example": example, "level": level}

HR = [
    q("Tell me about yourself.", "education|experience|skills|goal", "I am pursuing my graduation in computer science. I enjoy building web applications and have developed projects using Python and SQL. I am looking for an opportunity to apply my skills, learn from a team, and contribute to practical projects.", "Beginner"),
    q("Why do you want to join this company?", "company|role|skills|learn|contribute", "I researched your products and the responsibilities of this role. My skills align with the work, and I am excited about learning from experienced colleagues while contributing to the team's goals.", "Beginner"),
    q("What are your strengths and areas for improvement?", "strength|example|improve|practice", "My strength is problem-solving. For example, I debugged a difficult project issue by breaking it into smaller parts. I am improving my presentation skills through regular practice and feedback.", "Beginner"),
    q("Describe a time you worked effectively in a team.", "team|task|action|result|communication", "During a group project, we were behind schedule. I coordinated tasks and communicated progress daily. We resolved dependencies early and completed the project before the deadline.", "Intermediate"),
    q("Tell me about a challenge you faced and how you handled it.", "challenge|action|result|learn", "When a project feature failed near our deadline, I reproduced the issue, identified the root cause, and tested a simpler solution. We delivered on time, and I learned to test earlier.", "Intermediate"),
    q("How do you prioritize tasks with competing deadlines?", "priority|deadline|plan|communication", "I list tasks, assess urgency and impact, break work into milestones, and communicate trade-offs early. I review the plan as new requirements emerge.", "Intermediate"),
    q("Describe a time you received constructive feedback.", "feedback|listen|action|improvement", "A teammate suggested my code was hard to maintain. I listened, asked for specific examples, refactored the code, and introduced clearer names. The team found it easier to review.", "Intermediate"),
    q("How would you handle a disagreement with a teammate?", "listen|perspective|respect|solution", "I would listen to their reasoning, explain my concerns respectfully, compare options against the project goals, and work toward a shared solution or seek guidance when needed.", "Advanced"),
    q("Tell me about a failure and what you learned from it.", "failure|responsibility|action|learn|result", "I underestimated the work needed for a feature and missed a milestone. I took responsibility, revised my estimates, and began tracking smaller deliverables. My next project stayed on schedule.", "Advanced"),
    q("Where do you see yourself in five years?", "learning|skills|responsibility|growth", "I want to develop strong technical skills, take ownership of increasingly complex work, and contribute to a team while continuously learning and growing professionally.", "Beginner"),
]
GENERAL = [
    q("Explain the four pillars of object-oriented programming.", "encapsulation|abstraction|inheritance|polymorphism", "Encapsulation groups data and controls access. Abstraction hides implementation details. Inheritance lets a class reuse or extend behavior. Polymorphism allows different implementations to share an interface.", "Beginner"),
    q("What is the difference between a stack and a queue?", "LIFO|FIFO|push|pop|enqueue|dequeue", "A stack uses last-in, first-out order, while a queue uses first-in, first-out. Stacks support push and pop; queues support enqueue and dequeue.", "Beginner"),
    q("Explain time complexity and why Big O notation matters.", "growth|input|complexity|worst|constant|linear", "Big O describes how an algorithm's resource usage grows as input size increases. It helps compare scalability independently of hardware. Linear search is O(n), while binary search on sorted data is O(log n).", "Intermediate"),
    q("What is a REST API and how does it work?", "HTTP|resources|stateless|GET|POST|JSON", "REST is an architectural style for APIs organized around resources. Clients use HTTP methods such as GET and POST, exchanging representations such as JSON. Requests are stateless.", "Intermediate"),
    q("How would you debug an application that suddenly becomes slow?", "reproduce|logs|measure|profile|bottleneck|test", "I would reproduce the issue, inspect logs and metrics, profile code and database queries, isolate the bottleneck, apply a targeted fix, and test before deploying.", "Advanced"),
    q("What is the difference between a process and a thread?", "memory|process|thread|shared|execution", "A process has its own address space and resources. Threads are units of execution inside a process and normally share its address space, making communication faster but requiring synchronization.", "Intermediate"),
    q("How do you design a maintainable software project?", "modular|tests|documentation|separation|review", "I separate concerns into modules, use descriptive names, automate tests, document interfaces, and review changes. I avoid unnecessary coupling and refactor incrementally.", "Advanced"),
    q("What is version control and why use Git?", "history|commit|branch|merge|collaboration", "Git tracks code history using commits, supports branches and merges, and allows teams to collaborate and recover previous versions.", "Beginner"),
    q("Explain authentication and authorization.", "identity|permission|access|verify", "Authentication verifies who a user is. Authorization decides which actions or resources that verified user is permitted to access.", "Beginner"),
    q("What is a race condition and how can it be prevented?", "concurrent|shared|timing|lock|atomic", "A race condition occurs when an outcome depends on the timing of concurrent access to shared state. Synchronization, atomic operations, or avoiding shared mutable state can prevent it.", "Advanced"),
]
PYTHON = [
    q("What is the difference between a list and a tuple in Python?", "mutable|immutable|ordered|list|tuple", "Both are ordered sequences. A list is mutable and supports changing elements; a tuple is immutable and is useful for fixed collections. A tuple can be hashable if its elements are hashable.", "Beginner"),
    q("How do Python dictionaries work?", "key|value|hash|lookup|unique", "A dictionary maps unique hashable keys to values. Hashing enables efficient average-case lookup, insertion, and deletion.", "Beginner"),
    q("Explain Python exception handling.", "try|except|finally|raise", "Code that may fail goes in a try block. Except catches specified exceptions, finally runs cleanup regardless of the outcome, and raise explicitly signals an exception.", "Beginner"),
    q("What are Python generators and when would you use one?", "yield|iterator|lazy|memory|iteration", "A generator yields values lazily rather than materializing all results at once. It is helpful when processing large files or streams with limited memory.", "Intermediate"),
    q("Explain decorators in Python.", "function|wrapper|behavior|callable|@", "A decorator takes a callable and returns a callable that can extend its behavior without changing the original source. Common uses include logging or authentication.", "Intermediate"),
    q("What is the purpose of a virtual environment?", "dependencies|isolate|version|project", "A virtual environment isolates a project's installed dependencies and versions from those of other projects and the global Python installation.", "Beginner"),
    q("Explain Flask routing and request handling.", "route|URL|function|request|response", "A route associates a URL and allowed HTTP methods with a view function. Flask invokes the function for a matching request and converts its return value into an HTTP response.", "Intermediate"),
    q("How would you handle database transactions in a Flask application?", "transaction|commit|rollback|connection|error", "I open a request-scoped connection, execute parameterized queries inside a transaction, commit successful changes, roll back on exceptions, and close the connection.", "Advanced"),
    q("What is the difference between shallow copy and deep copy?", "reference|nested|copy|independent", "A shallow copy creates a new outer object but shares references to nested objects. A deep copy recursively copies nested objects to produce independent structures.", "Intermediate"),
    q("How would you test a Python web API?", "unit|integration|test client|assert|mock|status", "I use unit tests for business logic and integration tests with a test client and temporary database. I assert status codes and response data and mock external services.", "Advanced"),
]
FRONTEND = [
    q("What is semantic HTML and why does it matter?", "meaning|accessibility|structure|screen reader", "Semantic HTML uses elements like main, nav, and article to communicate structure and meaning. It improves accessibility and maintainability.", "Beginner"),
    q("Explain the CSS box model.", "content|padding|border|margin", "The box model consists of content, padding, border, and margin. With border-box sizing, the declared width includes padding and border.", "Beginner"),
    q("What is the difference between Flexbox and CSS Grid?", "one-dimensional|two-dimensional|row|column|layout", "Flexbox is primarily one-dimensional and suits rows or columns. Grid supports two-dimensional layouts, coordinating rows and columns together.", "Beginner"),
    q("Explain JavaScript promises and async/await.", "promise|asynchronous|resolve|reject|await|error", "A promise represents eventual success or failure. Async functions return promises, and await pauses their execution until a promise settles. Errors can be handled with try/catch.", "Intermediate"),
    q("How does event delegation work in JavaScript?", "bubbling|parent|listener|target", "Event delegation attaches a listener to a parent, relying on event bubbling and inspecting the target. It reduces listeners and handles dynamically created elements.", "Intermediate"),
    q("How do you improve web application accessibility?", "keyboard|contrast|labels|semantic|focus|screen reader", "I use semantic elements, meaningful labels, keyboard navigation, sufficient contrast, visible focus, and screen-reader testing to make interactions accessible.", "Intermediate"),
    q("How would you optimize the performance of a web page?", "measure|lazy|compress|cache|bundle|network", "I measure performance first, optimize images and assets, cache resources, reduce unused JavaScript, and lazy-load noncritical content.", "Advanced"),
    q("What is the DOM?", "document|tree|nodes|JavaScript|HTML", "The Document Object Model is a tree of document nodes. JavaScript can read and modify the tree, respond to events, and update page content.", "Beginner"),
    q("Explain cross-site scripting and how to prevent it.", "untrusted|escape|sanitize|content security policy|textContent", "XSS occurs when untrusted input executes as script. Use context-aware output escaping, safe DOM APIs such as textContent, sanitization where needed, and a restrictive CSP.", "Advanced"),
    q("How would you handle API loading and error states in a frontend?", "loading|error|retry|empty|feedback", "I represent loading, success, empty, and error states explicitly, disable duplicate submissions, provide clear error feedback, and offer a retry when appropriate.", "Advanced"),
]
SQL = [
    q("What is a primary key and a foreign key?", "unique|identify|reference|relationship|integrity", "A primary key uniquely identifies a row. A foreign key references a key in another or the same table, enforcing referential integrity.", "Beginner"),
    q("Explain the difference between INNER JOIN and LEFT JOIN.", "matching|left|all|null|rows", "INNER JOIN returns matching rows from both tables. LEFT JOIN returns every row from the left table, with NULL for unmatched right-side columns.", "Beginner"),
    q("What is database normalization?", "redundancy|dependencies|integrity|tables", "Normalization organizes relational data to reduce redundancy and update anomalies by separating tables according to dependencies.", "Intermediate"),
    q("What is an index and when might it hurt performance?", "lookup|query|read|write|storage", "An index helps find rows efficiently without scanning everything. It consumes storage and adds maintenance work to inserts, updates, and deletes.", "Intermediate"),
    q("Explain ACID properties in database transactions.", "atomicity|consistency|isolation|durability", "Atomicity means all or nothing; consistency preserves valid state; isolation controls concurrent transaction effects; durability preserves committed changes.", "Intermediate"),
    q("What is the difference between WHERE and HAVING?", "filter|rows|groups|aggregate|GROUP BY", "WHERE filters rows before grouping or aggregation. HAVING filters groups after aggregation, often based on aggregate values.", "Beginner"),
    q("How would you investigate a slow SQL query?", "explain|plan|index|scan|join|measure", "I inspect the execution plan, look for full scans, inefficient joins, and missing indexes; then test changes with representative data and measure the results.", "Advanced"),
    q("How do parameterized queries prevent SQL injection?", "parameter|data|query|separate|input", "Parameters are supplied separately from the SQL statement, so the database treats input as data rather than executable SQL syntax.", "Intermediate"),
    q("What are database transaction isolation levels?", "dirty read|non-repeatable|phantom|serializable|concurrent", "Isolation levels control which effects of concurrent transactions are visible, balancing consistency anomalies and concurrency performance. Serializable offers the strongest standard isolation.", "Advanced"),
    q("How can you find duplicate records in a table?", "GROUP BY|COUNT|HAVING|greater", "Group rows by the columns that define duplicates, count each group, and use HAVING COUNT(*) > 1 to identify duplicates.", "Beginner"),
]
BANKS = {"Software Developer": GENERAL, "Python Developer": PYTHON, "Frontend Developer": FRONTEND, "SQL / Data Analyst": SQL}
LEVELS = ["Beginner", "Intermediate", "Advanced"]

def choose(bank, count, level):
    order = sorted(LEVELS, key=lambda x: abs(LEVELS.index(x)-LEVELS.index(level)))
    out = []
    for tier in order:
        pool = [item for item in bank if item["level"] == tier]
        random.shuffle(pool)
        out.extend(pool)
    return out[:count]

def get_questions(kind, role, level, count):
    tech = BANKS[role]
    if kind == "HR":
        groups = [("HR", x) for x in choose(HR, count, level)]
    elif kind == "Technical":
        groups = [("Technical", x) for x in choose(tech, count, level)]
    else:
        t = choose(tech, (count+1)//2, level); h = choose(HR, count//2, level)
        groups = [v for pair in zip([("Technical", x) for x in t], [("HR", x) for x in h]) for v in pair]
        if len(t)>len(h): groups.append(("Technical",t[-1]))
    return [{**item, "category": cat} for cat,item in groups]
