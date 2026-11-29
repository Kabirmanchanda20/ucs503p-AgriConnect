import os
import win32com.client

def convert_docx_to_pdf(docx_path, pdf_path):
    abs_docx = os.path.abspath(docx_path)
    abs_pdf = os.path.abspath(pdf_path)
    
    word = win32com.client.DispatchEx('Word.Application')
    word.Visible = False
    word.DisplayAlerts = 0
    try:
        doc = word.Documents.Open(abs_docx)
        doc.SaveAs2(abs_pdf, 17)
        doc.Close()
        print(f"Successfully converted {docx_path} -> {pdf_path}")
        return True
    except Exception as e:
        print(f"Error converting {docx_path}: {e}")
        return False
    finally:
        word.Quit()

if __name__ == '__main__':
    convert_docx_to_pdf('AgriConnect_UCS503_Project_Report.docx', 'AgriConnect_UCS503_Project_Report.pdf')
