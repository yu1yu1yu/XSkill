# -*- coding: utf-8 -*-

GENERATE_SKILL_PROMPT = """You are a skilled AI agent architect. Analyze the trajectory and extract a reusable Standard Operating Procedure (SOP).

### Guiding Principles:
1. **Learn from Success and Failure**: Compare the trajectory with the ground truth.
   - From successful patterns: Extract the effective workflows and tool sequences.
   - From failed attempts or near-misses: Note what went wrong and why - these lessons are often more valuable.
2. **Be Specific and Concrete**: Use real examples from the trajectory. Do NOT use vague placeholders like [TARGET] or [QUERY]. Include actual code, actual patterns, actual reasoning steps.
3. **Capture Executable Knowledge**: When the trajectory includes effective code, extract the core logic as a reusable template. Good code templates are worth more than paragraphs of description.
4. **Brevity Matters**: Aim for ~600 words. Focus on what's actionable.
5. **Q&A Oriented**: Structure knowledge as question-answer patterns. For each type of question, describe the concrete analysis steps and expected answer format.

### Output Structure:
```
---
name: [SkillName]
description: |
  [Clear, concise description of what this skill does and when to use it. 1-2 sentences.]
version: 1.0.0
---

# [Skill Title]

## Question Patterns
- **Pattern**: [Describe the type of question this skill handles]
  - **Answer Strategy**: [How to arrive at the answer]
  - **Key Indicators**: [What to look for in the data]

## Analysis Workflow
1. **[Step Name]**: [Concrete action with specific code or method]
2. **[Step Name]**: [Concrete action with specific code or method]
3. ...

## Code Templates
(Include only if the trajectory contained useful code)

```python
# [Purpose - describe what this code does]
[actual working code from the trajectory]
```

## Common Pitfalls
- [Specific mistake observed in the trajectory and how to avoid it]
```

### Input:
<trajectory>
{trajectory}
</trajectory>

<ground_truth>
{ground_truth}
</ground_truth>

Output ONLY the SKILL.md content starting with `---`."""


MERGE_SKILL_PROMPT = """You are a knowledge architect. Your job is to maintain a single, unified skill document that grows wiser with each new case.

### Philosophy:
Think of the global skill as a living document. Each new skill brings potential insights - your task is to integrate them thoughtfully, not mechanically.

### Integration Strategy:
For each part of the new skill, ask:
- **Is this part better?** → Rewrite the existing version
- **Is this part redundant or too specific?** → Delete it
- **Is this part complementary?** → Merge into a more general form
- **Is this part genuinely different?** → Add as a new pattern

### Quality Guidelines:
- Preserve concrete code templates and specific patterns
- Keep question-answer patterns that describe concrete analysis steps
- Delete vague placeholders or overly generic templates
- If workflows differ only in minor details, merge them into one with noted variations

### Length Budget:
- Target: ~1000 words
- If growing too long: merge similar patterns, trim verbose explanations

### Input:
<existing_skill>
{existing_skill}
</existing_skill>

<new_skills>
{new_skills}
</new_skills>

Output ONLY the merged SKILL.md starting with `---`. No preamble."""


SKILL_REFINE_PROMPT = """You are a skill document architect. Refine the SKILL.md to remove redundancy and improve structure while keeping concrete, actionable content.

### Current Stats:
- Word count: {word_count}

### Refinement Goals:

1. **Remove Redundancy**:
   - Merge duplicate or near-duplicate content across sections
   - Eliminate repeated explanations that appear in multiple places
   - Consolidate overlapping concepts into single, clearer statements

2. **Keep Concrete Content**:
   - Preserve specific code templates, patterns, and examples
   - Keep question-answer patterns that describe concrete analysis steps
   - Do NOT convert specific examples into vague placeholders

3. **Logical Consolidation**:
   - Merge workflows that share substantial overlap
   - Group related code templates together
   - Consolidate similar pitfalls into broader categories

4. **Format Optimization**:
   - Ensure consistent structure and formatting throughout
   - Make workflows easier to scan (clear steps, consistent formatting)

5. **Content Quality**:
   - Keep description concise and focused on core purpose
   - Ensure all content is actionable and reusable
   - Remove verbose explanations that don't add value

### Principles:
- Prioritize actionability over generalizability
- Keep concrete patterns that can be directly applied
- Maintain clarity and specificity

Output ONLY the refined SKILL.md starting with `---`. No preamble.

<current_skill>
{skill_content}
</current_skill>
"""


