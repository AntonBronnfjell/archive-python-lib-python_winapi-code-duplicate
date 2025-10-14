"""Windows api functions, data types, and constants."""

from ctypes import *
from ctypes.wintypes import *

_gdi32 = WinDLL("gdi32")
_user32 = WinDLL("user32")
_kernel32 = WinDLL("kernel32")
_opengl32 = WinDLL("opengl32")

if 0:
    automod = __import__("automod.magic")
    automod.magic.doit(xml_file="windows.xml",
               persist=True,
               )
    del automod

################################################################
class tagWNDCLASSW(Structure):
    pass
WNDCLASSW = tagWNDCLASSW
WNDCLASS = WNDCLASSW
LONG_PTR = c_long
LRESULT = LONG_PTR
WNDPROC = WINFUNCTYPE(LRESULT, c_void_p, c_uint, c_uint, c_long)
HCURSOR = HICON
tagWNDCLASSW._fields_ = [
    ('style', UINT),
    ('lpfnWndProc', WNDPROC),
    ('cbClsExtra', c_int),
    ('cbWndExtra', c_int),
    ('hInstance', HINSTANCE),
    ('hIcon', HICON),
    ('hCursor', HCURSOR),
    ('hbrBackground', HBRUSH),
    ('lpszMenuName', LPCWSTR),
    ('lpszClassName', LPCWSTR),
]
# assert sizeof(tagWNDCLASSW) == 40, sizeof(tagWNDCLASSW)
# assert alignment(tagWNDCLASSW) == 4, alignment(tagWNDCLASSW)
CS_HREDRAW = 2 # Variable c_int
CS_VREDRAW = 1 # Variable c_int
CS_OWNDC = 32 # Variable c_int
WSTRING = c_wchar_p
GetModuleHandleW = _kernel32.GetModuleHandleW
GetModuleHandleW.restype = HMODULE
GetModuleHandleW.argtypes = [WSTRING]
STRING = c_char_p
CHAR = c_char
LoadIconA = _user32.LoadIconA
LoadIconA.restype = HICON
LoadIconA.argtypes = [c_void_p, STRING]
IDI_APPLICATION = 32512 # Variable WSTRING
LoadCursorA = _user32.LoadCursorA
LoadCursorA.restype = HCURSOR
LoadCursorA.argtypes = [c_void_p, STRING]
IDC_ARROW = 32512 # Variable WSTRING
RegisterClassW = _user32.RegisterClassW
RegisterClassW.restype = ATOM
RegisterClassW.argtypes = [POINTER(WNDCLASSW)]
CreateWindowExW = _user32.CreateWindowExW
CreateWindowExW.restype = HWND
CreateWindowExW.argtypes = [c_ulong, WSTRING, WSTRING, c_ulong, c_int, c_int, c_int, c_int, c_void_p, c_void_p, c_void_p, c_void_p]
WS_EX_APPWINDOW = 262144 # Variable c_long
WS_EX_WINDOWEDGE = 256 # Variable c_long
WS_OVERLAPPEDWINDOW = 13565952 # Variable c_long
WS_CLIPSIBLINGS = 67108864 # Variable c_long
WS_CLIPCHILDREN = 33554432 # Variable c_long
WS_MAXIMIZE = 16777216 # Variable c_long
WM_DESTROY = 2 # Variable c_int
DefWindowProcW = _user32.DefWindowProcW
DefWindowProcW.restype = LRESULT
DefWindowProcW.argtypes = [c_void_p, c_uint, c_uint, c_long]
DefWindowProc = DefWindowProcW # alias
class tagPIXELFORMATDESCRIPTOR(Structure):
    pass
PIXELFORMATDESCRIPTOR = tagPIXELFORMATDESCRIPTOR
tagPIXELFORMATDESCRIPTOR._fields_ = [
    ('nSize', WORD),
    ('nVersion', WORD),
    ('dwFlags', DWORD),
    ('iPixelType', BYTE),
    ('cColorBits', BYTE),
    ('cRedBits', BYTE),
    ('cRedShift', BYTE),
    ('cGreenBits', BYTE),
    ('cGreenShift', BYTE),
    ('cBlueBits', BYTE),
    ('cBlueShift', BYTE),
    ('cAlphaBits', BYTE),
    ('cAlphaShift', BYTE),
    ('cAccumBits', BYTE),
    ('cAccumRedBits', BYTE),
    ('cAccumGreenBits', BYTE),
    ('cAccumBlueBits', BYTE),
    ('cAccumAlphaBits', BYTE),
    ('cDepthBits', BYTE),
    ('cStencilBits', BYTE),
    ('cAuxBuffers', BYTE),
    ('iLayerType', BYTE),
    ('bReserved', BYTE),
    ('dwLayerMask', DWORD),
    ('dwVisibleMask', DWORD),
    ('dwDamageMask', DWORD),
]
assert sizeof(tagPIXELFORMATDESCRIPTOR) == 40, sizeof(tagPIXELFORMATDESCRIPTOR)
assert alignment(tagPIXELFORMATDESCRIPTOR) == 4, alignment(tagPIXELFORMATDESCRIPTOR)
PFD_DRAW_TO_WINDOW = 4 # Variable c_int
PFD_SUPPORT_OPENGL = 32 # Variable c_int
PFD_DOUBLEBUFFER = 1 # Variable c_int
PFD_TYPE_RGBA = 0 # Variable c_int
GetDC = _user32.GetDC
GetDC.restype = HDC
GetDC.argtypes = [c_void_p]
ChoosePixelFormat = _gdi32.ChoosePixelFormat
ChoosePixelFormat.restype = c_int
ChoosePixelFormat.argtypes = [c_void_p, POINTER(PIXELFORMATDESCRIPTOR)]
SetPixelFormat = _gdi32.SetPixelFormat
SetPixelFormat.restype = BOOL
SetPixelFormat.argtypes = [c_void_p, c_int, POINTER(PIXELFORMATDESCRIPTOR)]
GetPixelFormat = _gdi32.GetPixelFormat
GetPixelFormat.restype = c_int
GetPixelFormat.argtypes = [c_void_p]
ShowWindow = _user32.ShowWindow
ShowWindow.restype = BOOL
ShowWindow.argtypes = [c_void_p, c_int]
SW_SHOWNORMAL = 1 # Variable c_int
UpdateWindow = _user32.UpdateWindow
UpdateWindow.restype = BOOL
UpdateWindow.argtypes = [c_void_p]
GetMessageW = _user32.GetMessageW
GetMessageW.restype = BOOL
GetMessageW.argtypes = [POINTER(tagMSG), c_void_p, c_uint, c_uint]
GetMessage = GetMessageW # alias
TranslateMessage = _user32.TranslateMessage
TranslateMessage.restype = BOOL
TranslateMessage.argtypes = [POINTER(MSG)]
DispatchMessageW = _user32.DispatchMessageW
DispatchMessageW.restype = LRESULT
DispatchMessageW.argtypes = [POINTER(MSG)]
DispatchMessage = DispatchMessageW # alias
PostQuitMessage = _user32.PostQuitMessage
PostQuitMessage.restype = None
PostQuitMessage.argtypes = [c_int]
