# Ontology method for research topics

## Purpose

For this project, an ontology is a small, teaching-oriented model of a topic. It is not a claim to represent the entire academic domain and does not need RDF, OWL, or a database unless a later use case requires them.

## Recommended iterative method

1. **Define scope and users.** State the topic boundary, learner audience, intended use, maintainer, and what the ontology will help answer.
2. **Write competency questions.** Examples: “What must a learner know before attention?”, “Which lesson introduces embeddings?”, “What misconception does this example correct?”, and “Which source supports this definition?”
3. **Consider reuse.** Look for authoritative vocabularies, standards, and existing ontologies. Reuse or map terms only when their meaning and scope fit; otherwise record them as inspiration.
4. **Enumerate terms.** Collect important nouns, verbs, aliases, acronyms, tools, methods, outcomes, and misconceptions from sources and the planned curriculum.
5. **Define concepts.** Give every concept a stable ID, preferred label, aliases, concise definition, scope note, and source references.
6. **Define relation types.** Use a small controlled set such as `broader-than`, `prerequisite-for`, `part-of`, `used-by`, `contrasts-with`, `example-of`, `supports`, and `misconception-about`. Define direction explicitly.
7. **Map coverage.** Link each concept to lessons, diagrams, code examples, exercises, and references. Identify concepts with no teaching coverage and lessons with unsupported claims.
8. **Validate with competency questions.** Try to answer each question using only the ontology and linked resources. Revise the model when answers are missing or ambiguous.
9. **Review with a domain-aware person or a second pass.** Check definitions, aliases, relationship direction, circular prerequisites, overloaded terms, and unsupported inferences.
10. **Version it.** Record changes when research changes the scope or meaning of a concept.

## Practical file format

Use YAML or JSON as the canonical structured file because it is readable, diffable, and easy to transform into HTML or Mermaid. Use Mermaid as a derived visual graph, not the only source of truth.

Minimum concept fields:

```yaml
- id: attention
  label: Attention
  aliases: [self-attention]
  definition: ...
  scope_note: ...
  prerequisites: [embeddings]
  related: [transformer]
  lessons: [04]
  sources: [2]
```

## Quality checks

- Every concept has one preferred label and a stable ID.
- Aliases do not silently introduce a different meaning.
- Every relationship has an explicit direction and defined meaning.
- `prerequisite-for` does not contain cycles unless the cycle is documented as intentional.
- Definitions are concise and source-backed.
- Important misconceptions are represented separately from factual concepts.
- Every concept is covered by a lesson, exercise, diagram, or explicitly marked as future scope.
- The graph remains small enough for a learner to navigate.

## Useful standards

SKOS provides useful vocabulary ideas for preferred, alternative, and hidden labels, plus broader, narrower, and related relationships. Adopt those ideas when useful; do not add formal semantic-web complexity without a concrete requirement.
