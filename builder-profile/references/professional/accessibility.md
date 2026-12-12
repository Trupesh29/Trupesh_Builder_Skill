# Accessibility and inclusive interaction

**Load when:** building or changing UI controls, navigation, forms, dialogs, charts or responsive content.

- Use native semantic elements when possible. Ensure controls have accessible names, labels, roles and states; associate errors and instructions with inputs. Preserve meaningful heading order and landmarks. Do not encode meaning by color alone; provide text or shape alternatives.
- Verify keyboard navigation, logical tab order, visible focus and activation. For dialogs use appropriate accessible semantics, initial focus, containment, Escape where appropriate and focus return. Avoid trapping users or hiding focused content. Support reduced motion and alternatives to gestures or hover-only actions.
- Use readable text, appropriate contrast for its actual size and role, clear interaction states, and the user's 44 px touch-target preference unless a justified pattern requires otherwise. Check zoom, long content, localization, narrow/wide layouts and no page overflow. Essential content must remain available at target breakpoints.
- Charts and complex visuals need meaningful labels and accessible summaries or data alternatives. Announce important async status changes appropriately without flooding assistive technology. Preserve entered data and explain how to correct errors.

## Evidence
Inspect actual rendered states, use keyboard and pointer flows, check computed contrast and accessible names, and run available automated accessibility checks. Automated tools catch only part of accessibility; manual and assistive-technology testing may be needed. Source checks and passing axe-like scans do not establish complete conformance. Report the tested scope and remaining gaps.
