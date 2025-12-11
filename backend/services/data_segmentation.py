import re
import pymupdf
from ftfy import fix_text
from typing import Tuple
from backend.services.consts import HEADING_MAP # type:ignore
final_data : dict = {}

def pdf_to_string(raw_pdf: bytes) -> str:
    raw_text = ""
    # doc = pymupdf.open(stream=raw_pdf, filetype="pdf")
    doc = pymupdf.open(stream=raw_pdf, filetype="pdf")
    for page in doc:
        text = page.get_text() # type: ignore
        raw_text+=str(text)
    doc.close()
    raw_text = fix_text(raw_text)
    return raw_text

def get_all_lines(raw_text: str) -> list[str]:
    lines = raw_text.splitlines()
    return lines
  

def is_heading(line: str) -> Tuple[str,bool]:
    clean_line = line.lower()
    clean_line = re.sub(r'[:\-–|_/]+$', '', clean_line)
    clean_line = re.sub(r'[:\-–|_/]+', ' ', clean_line)
    clean_line = clean_line.strip()
    
    section = HEADING_MAP.get(clean_line)
    if section:
        return section, True
    else:
        return clean_line, False
    

def section_content(lines: list[str], index: int, n: int) -> Tuple[str, int]:
    content = []
    index += 1
    while index < n and not is_heading(lines[index])[1]:
        content.append(lines[index].strip())
        index += 1
    content = "\n".join(content).strip()
    
    return content, index

def add_to_dict(heading:str, lines: list[str], index:int, n_lines: int) ->int:
    content, index = section_content(lines, index, n_lines)

    if heading in final_data:
        if content:
            final_data[heading] += "\n" + content
    else:
        final_data[heading] = content

    return index 

def segment(lines: list[str]) -> None:
    index = 0
    n_lines = len(lines)
    while index < n_lines:
        line, is_head = is_heading(lines[index])
        if is_head:
            end_of_section = add_to_dict(line, lines, index, n_lines)
            index = end_of_section
            continue
        elif not is_head:
            if 'other' not in final_data:
                final_data['other'] = ""
            final_data['other'] += f"{line}\n"
        index+=1

def parse_resume(raw_pdf: bytes) -> dict:
    final_data.clear()
    pdf_text = pdf_to_string(raw_pdf)
    lines = get_all_lines(pdf_text)
    segment(lines=lines)
    
    return final_data