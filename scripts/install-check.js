#!/usr/bin/env node
/**
 * Post-install check for AI Idea Generator skill
 * 
 * Validates Python installation and provides setup instructions
 */

const { execSync } = require('child_process');
const fs = require('fs');
const path = require('path');

console.log('🚀 AI Idea Generator Skill - Installation Check\n');

// Check Python
let pythonInstalled = false;
try {
  const pythonVersion = execSync('python --version', { encoding: 'utf8', stdio: 'pipe' });
  console.log(`✅ Python found: ${pythonVersion.trim()}`);
  pythonInstalled = true;
} catch (e) {
  try {
    const pythonVersion = execSync('python3 --version', { encoding: 'utf8', stdio: 'pipe' });
    console.log(`✅ Python found: ${pythonVersion.trim()}`);
    pythonInstalled = true;
  } catch (e2) {
    console.log('❌ Python not found. Please install Python 3.8+');
  }
}

// Check if dependencies are installed
if (pythonInstalled) {
  console.log('\n📦 Checking Python dependencies...');
  try {
    execSync('pip show playwright >nul 2>&1', { encoding: 'utf8' });
    console.log('✅ Playwright installed');
  } catch (e) {
    console.log('⚠️  Playwright not installed. Run: pip install -r requirements.txt');
  }
}

// Check cache directory
const dataDir = path.join(__dirname, 'data');
if (!fs.existsSync(dataDir)) {
  fs.mkdirSync(dataDir, { recursive: true });
  console.log('\n🗄️  Created data directory');
}

// MCP setup instructions
console.log('\n🔧 Optional: MCP Tools Setup');
console.log('For live research (real-time community sizes, competitor pricing):');
console.log('');
console.log('1. Install MCP servers:');
console.log('   npm install -g @modelcontextprotocol/server-playwright');
console.log('   npm install -g @mcp/brave-search');
console.log('');
console.log('2. Get Brave API key: https://brave.com/search/api/');
console.log('');
console.log('3. See references/mcp-usage.md for full setup');
console.log('');

// Usage instructions
console.log('✅ Installation complete!\n');
console.log('📖 Usage:');
console.log('   /ai-idea-generator I want AI startup ideas in healthcare');
console.log('');
console.log('🔗 Repository:');
console.log('   https://github.com/KJ-AIML/ai-idea-generator-skill');
console.log('');
