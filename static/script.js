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

    document.getElementById("tokensOutput").textContent = formatOutput(data.tokens);
    document.getElementById("parseOutput").textContent = formatOutput(data.parsed);
    document.getElementById("tacOutput").textContent = formatOutput(data.tac);
    document.getElementById("optimizedTacOutput").textContent = formatOutput(data.optimized_tac);
    document.getElementById("optLogOutput").textContent = formatOutput(data.optimization_log);
    document.getElementById("assemblyOutput").textContent = formatOutput(data.assembly);
  } catch (error) {
    document.getElementById("tokensOutput").textContent = "Error: Unable to compile code.";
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
  document.getElementById("tacOutput").textContent = "No output yet...";
  document.getElementById("optimizedTacOutput").textContent = "No output yet...";
  document.getElementById("optLogOutput").textContent = "No output yet...";
  document.getElementById("assemblyOutput").textContent = "No output yet...";
}

function loadSample() {
  document.getElementById("codeInput").value = `a = 2 + 3
b = a * 4
if b > 10:
    c = b - 1`;
}

function setLoadingState() {
  document.getElementById("tokensOutput").textContent = "Generating tokens...";
  document.getElementById("parseOutput").textContent = "Parsing source code...";
  document.getElementById("tacOutput").textContent = "Generating TAC...";
  document.getElementById("optimizedTacOutput").textContent = "Applying optimizations...";
  document.getElementById("optLogOutput").textContent = "Collecting optimization logs...";
  document.getElementById("assemblyOutput").textContent = "Generating x86-like assembly...";
}