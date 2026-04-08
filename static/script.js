async function compileCode() {
  const code = document.getElementById("codeInput").value.trim();

  if (!code) {
    alert("Please enter Python code first.");
    return;
  }

  setLoadingState();

  try {
    const res = await fetch("/compile", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ code })
    });

    const data = await res.json();

    if (!data.success) {
      document.getElementById("tokensOutput").textContent = data.error || "Error: Unable to compile code.";
      document.getElementById("parseOutput").textContent = "No output yet...";
      document.getElementById("semanticOutput").textContent = "No output yet...";
      document.getElementById("tacOutput").textContent = "No output yet...";
      document.getElementById("optimizedTacOutput").textContent = "No output yet...";
      document.getElementById("optLogOutput").textContent = "No output yet...";
      document.getElementById("assemblyOutput").textContent = "No output yet...";
      return;
    }

    document.getElementById("tokensOutput").textContent = formatOutput(data.tokens);
    document.getElementById("parseOutput").textContent = formatOutput(data.parsed);
    document.getElementById("semanticOutput").textContent = formatOutput(data.semantic);
    document.getElementById("tacOutput").textContent = formatOutput(data.tac);
    document.getElementById("optimizedTacOutput").textContent = formatOutput(data.optimized_tac);
    document.getElementById("optLogOutput").textContent = formatOutput(data.optimization_log);
    document.getElementById("assemblyOutput").textContent = formatOutput(data.assembly);

  } catch (error) {
    document.getElementById("tokensOutput").textContent = "Error: Unable to compile code.";
    document.getElementById("parseOutput").textContent = "No output yet...";
    document.getElementById("semanticOutput").textContent = "No output yet...";
    document.getElementById("tacOutput").textContent = "No output yet...";
    document.getElementById("optimizedTacOutput").textContent = "No output yet...";
    document.getElementById("optLogOutput").textContent = "No output yet...";
    document.getElementById("assemblyOutput").textContent = "No output yet...";
    console.error(error);
  }
}

function formatOutput(data) {
  if (!data) return "No output.";

  if (Array.isArray(data)) {
    if (data.length === 0) return "No output.";
    return data
      .map(item => typeof item === "object" ? JSON.stringify(item, null, 2) : item)
      .join("\n");
  }

  if (typeof data === "object") {
    return JSON.stringify(data, null, 2);
  }

  return data.toString();
}

function clearAll() {
  document.getElementById("codeInput").value = "";

  document.getElementById("tokensOutput").textContent = "No output yet...";
  document.getElementById("parseOutput").textContent = "No output yet...";
  document.getElementById("semanticOutput").textContent = "No output yet...";
  document.getElementById("tacOutput").textContent = "No output yet...";
  document.getElementById("optimizedTacOutput").textContent = "No output yet...";
  document.getElementById("optLogOutput").textContent = "No output yet...";
  document.getElementById("assemblyOutput").textContent = "No output yet...";
}

function loadSample() {
  document.getElementById("codeInput").value = `x = 5
y = 2
z = 3
b = 4

a = (x + y + z) - (x * y) + z - x

if a > b:
    c = a + b
else:
    c = a - b`;
}

function setLoadingState() {
  document.getElementById("tokensOutput").textContent = "Generating tokens...";
  document.getElementById("parseOutput").textContent = "Parsing source code...";
  document.getElementById("semanticOutput").textContent = "Running semantic analysis...";
  document.getElementById("tacOutput").textContent = "Generating TAC...";
  document.getElementById("optimizedTacOutput").textContent = "Applying optimizations...";
  document.getElementById("optLogOutput").textContent = "Collecting optimization logs...";
  document.getElementById("assemblyOutput").textContent = "Generating x86-like assembly...";
}