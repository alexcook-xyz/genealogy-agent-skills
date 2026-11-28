param(
    [Parameter(Mandatory=$true)]
    [string]$Task,
    
    [string]$ScreenshotPath = ""
)

$prompt = "Use the chrome-devtools MCP tools to perform the following browser task: $Task."
if ($ScreenshotPath -ne "") {
    $prompt += " Take a screenshot of the page and save it to '$ScreenshotPath'."
}
$prompt += " Provide a clear summary of your findings, page content, and confirm any actions taken."

claude -p --dangerously-skip-permissions "$prompt"
