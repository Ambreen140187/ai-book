// Glossary Auto-Linking Rules
//
// 1. Term Matching: All glossary terms are matched case-insensitively
// 2. Word Boundaries: Terms are only linked when they appear as whole words (using word boundaries)
// 3. Priority: Longer terms are matched before shorter terms (e.g., "Large Language Model" before "Model")
// 4. Context Awareness: Terms inside HTML tags are not linked to avoid breaking existing links
// 5. Existing Links: Terms that are already inside links are not re-linked
// 6. Multiple Occurrences: All occurrences of a term in a document are linked
// 7. Definition Tooltip: Hovering over a linked term shows its definition
// 8. Navigation: Clicking a linked term navigates to the glossary page
//
// These rules are implemented in the AutoGlossaryContent component
export const GLOSSARY_LINKING_RULES = {
  caseInsensitive: true,
  wordBoundaries: true,
  priorityByLength: true,
  contextAware: true,
  avoidNestedLinks: true,
  linkAllOccurrences: true,
  showTooltips: true,
  navigateToGlossary: true
};

export default GLOSSARY_LINKING_RULES;