
from core.loader import load_lesson

metadata, content = load_lesson("content/foundations/inflation.md")

print("LESSON METADATA:")
print(metadata)

print("\nLESSON CONTENT:")
print(content)
