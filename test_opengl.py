import sys
import winapi

def MainWin():
     # Define Window Class
     wndclass = winapi.WNDCLASS()
     wndclass.style = winapi.CS_HREDRAW | winapi.CS_VREDRAW | \
         winapi.CS_OWNDC
     wndclass.lpfnWndProc = winapi.WNDPROC(WndProc)
     wndclass.cbClsExtra = wndclass.cbWndExtra = 0
     wndclass.hInstance = winapi.GetModuleHandleW(None)
     wndclass.hIcon = winapi.LoadIconA(0,
                                    winapi.c_char_p(winapi.IDI_APPLICATION))
     wndclass.hCursor = winapi.LoadCursorA(None,
                                        winapi.c_char_p(winapi.IDC_ARROW))
     wndclass.hbrBackground = 0
     wndclass.lpszMenuName = None
     wndclass.lpszClassName = u"opengl"

     # Register Window Class
     if not winapi.RegisterClassW(wndclass):
         raise WinError()

     # Create Window
     hwnd = winapi.CreateWindowExW(winapi.WS_EX_APPWINDOW | \
                                winapi.WS_EX_WINDOWEDGE,
                                wndclass.lpszClassName,
                                "concept window",
                                winapi.WS_OVERLAPPEDWINDOW | \
                                winapi.WS_CLIPSIBLINGS | \
                                winapi.WS_CLIPCHILDREN | \
                                winapi.WS_MAXIMIZE,
                                50,
                                50,
                                640,
                                480,
                                None,
                                None,
                                wndclass.hInstance,
                                None)

     # Set Pixel Format
     pfd = winapi.PIXELFORMATDESCRIPTOR()
     pfd.nSize = winapi.sizeof(winapi.PIXELFORMATDESCRIPTOR)
     pfd.nVersion = 1
     pfd.dwFlags = winapi.PFD_DRAW_TO_WINDOW | \
                   winapi.PFD_SUPPORT_OPENGL | \
                   winapi.PFD_DOUBLEBUFFER
     pfd.iPixelType = winapi.PFD_TYPE_RGBA
     pfd.cColorBits = 32
     pfd.cDepthBits = 32
     pfd.cStencilBits = 0
     pfd.cAccumBits = 0

     hdc = winapi.GetDC(hwnd)
     pixelFormat = winapi.ChoosePixelFormat(hdc, pfd)
     print("ChoosePixelFormat returned", pixelFormat)
     print("SetPixelFormat returned", \
         winapi.SetPixelFormat(hdc, pixelFormat, pfd))
     print("GetPixelFormat returned", \
         winapi.GetPixelFormat(hdc), "!!!\n")

     # Show Window
     winapi.ShowWindow(hwnd, winapi.SW_SHOWNORMAL)
     winapi.UpdateWindow(hwnd)

     # Pump Messages
     msg = winapi.MSG()
     pMsg = msg

     while winapi.GetMessage(pMsg, None, 0, 0) != 0:
         winapi.TranslateMessage(pMsg)
         winapi.DispatchMessage(pMsg)

     return msg.wParam

def WndProc(hwnd, message, wParam, lParam):
     if message == winapi.WM_DESTROY:
          winapi.PostQuitMessage(0)
          return 0

     return winapi.DefWindowProc(hwnd, message, wParam, lParam)

if __name__=='__main__':
     sys.exit(MainWin())
