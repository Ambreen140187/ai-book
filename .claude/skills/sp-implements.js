#!/usr/bin/env node

// .claude/skills/sp-implements.js
// Skill: sp.implements
// Description: Show what features are implemented in Claude Code

const { Command } = require('commander');
const program = new Command();

program
  .name('/sp.implements')
  .description('Show what features are implemented in Claude Code')
  .option('-v, --verbose', 'Show detailed information about each feature')
  .option('-c, --category <category>', 'Filter by category (all, core, tools, ai, security)')
  .action((options) => {
    showImplementedFeatures(options);
  });

function showImplementedFeatures(options) {
  const features = {
    core: [
      { name: 'File Operations', description: 'Read, write, edit files', status: 'Implemented' },
      { name: 'Code Search', description: 'Find files and content', status: 'Implemented' },
      { name: 'Git Integration', description: 'Git commands and workflows', status: 'Implemented' },
      { name: 'Task Management', description: 'Todo tracking and progress', status: 'Implemented' },
      { name: 'Multi-step Planning', description: 'Plan complex implementations', status: 'Implemented' }
    ],
    tools: [
      { name: 'Bash Commands', description: 'Execute shell commands', status: 'Implemented' },
      { name: 'Web Fetch', description: 'Fetch web content', status: 'Implemented' },
      { name: 'Web Search', description: 'Search the web for information', status: 'Implemented' },
      { name: 'Grep/Glob', description: 'Search files and content', status: 'Implemented' },
      { name: 'LSP Integration', description: 'Code intelligence features', status: 'Implemented' }
    ],
    ai: [
      { name: 'Code Generation', description: 'Generate code from requirements', status: 'Implemented' },
      { name: 'Code Analysis', description: 'Analyze existing code', status: 'Implemented' },
      { name: 'Bug Detection', description: 'Find and fix bugs', status: 'Implemented' },
      { name: 'Refactoring', description: 'Improve code structure', status: 'Implemented' },
      { name: 'Documentation', description: 'Generate docs from code', status: 'Implemented' }
    ],
    security: [
      { name: 'Security Scanning', description: 'Check for security issues', status: 'Implemented' },
      { name: 'Dependency Analysis', description: 'Analyze package dependencies', status: 'Implemented' },
      { name: 'Vulnerability Detection', description: 'Find known vulnerabilities', status: 'Implemented' },
      { name: 'Code Review', description: 'Security-focused code review', status: 'Implemented' }
    ]
  };

  console.log('📋 Claude Code - Implemented Features\n');

  let categoriesToShow = Object.keys(features);
  if (options.category && options.category !== 'all') {
    categoriesToShow = [options.category];
  }

  for (const category of categoriesToShow) {
    if (features[category]) {
      console.log(`\n${getCategoryEmoji(category)} ${category.toUpperCase()} FEATURES`);
      console.log('─'.repeat(50));

      for (const feature of features[category]) {
        const statusSymbol = feature.status === 'Implemented' ? '✅' : '⏳';
        console.log(`${statusSymbol} ${feature.name}`);

        if (options.verbose) {
          console.log(`   • ${feature.description}`);
          console.log('');
        }
      }
    }
  }

  if (!options.verbose) {
    console.log('\n💡 Tip: Use -v or --verbose flag for detailed descriptions');
  }

  console.log('\n✨ Claude Code enables comprehensive software engineering tasks');
}

function getCategoryEmoji(category) {
  const emojis = {
    core: '⚙️',
    tools: '🛠️',
    ai: '🤖',
    security: '🔒'
  };
  return emojis[category] || '📦';
}

program.parse(process.argv);