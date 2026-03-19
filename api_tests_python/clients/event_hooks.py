{\rtf1\ansi\ansicpg1251\cocoartf2868
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fnil\fcharset0 Menlo-Bold;\f1\fnil\fcharset0 Menlo-Regular;\f2\fmodern\fcharset0 Courier;
}
{\colortbl;\red255\green255\blue255;\red117\green66\blue151;\red245\green245\blue245;\red38\green38\blue38;
\red45\green94\blue123;\red124\green124\blue124;\red105\green155\blue4;}
{\*\expandedcolortbl;;\cssrgb\c53725\c34902\c65882;\cssrgb\c96863\c96863\c96863;\cssrgb\c20000\c20000\c20000;
\cssrgb\c22353\c44706\c55686;\cssrgb\c56078\c56078\c56078;\cssrgb\c48235\c65882\c0;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\deftab720
\pard\pardeftab720\partightenfactor0

\f0\b\fs21 \cf2 \cb3 \expnd0\expndtw0\kerning0
\outl0\strokewidth0 \strokec2 from
\f1\b0 \cf4 \strokec4  \cf5 \strokec5 httpx\cf4 \strokec4  
\f0\b \cf2 \strokec2 import
\f1\b0 \cf4 \strokec4  \cf5 \strokec5 Request\cf4 \strokec4 , \cf5 \strokec5 Response\cf4 \cb1 \strokec4 \
\

\f0\b \cf2 \cb3 \strokec2 from
\f1\b0 \cf4 \strokec4  \cf5 \strokec5 tools\cf4 \strokec4 .logger 
\f0\b \cf2 \strokec2 import
\f1\b0 \cf4 \strokec4  \cf5 \strokec5 get_logger\cf4 \cb1 \strokec4 \
\
\pard\pardeftab720\partightenfactor0
\cf6 \cb3 \strokec6 # \uc0\u1057 \u1086 \u1079 \u1076 \u1072 \u1077 \u1084  \u1083 \u1086 \u1075 \u1075 \u1077 \u1088  \u1076 \u1083 \u1103  HTTP-\u1082 \u1083 \u1080 \u1077 \u1085 \u1090 \u1072 \cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 logger\cf4 \strokec4  = \cf5 \strokec5 get_logger\cf4 \strokec4 (\cf7 \strokec7 "HTTP_CLIENT"\cf4 \strokec4 )\cb1 \
\
\
\pard\pardeftab720\partightenfactor0

\f0\b \cf2 \cb3 \strokec2 def
\f1\b0 \cf4 \strokec4  \cf5 \strokec5 log_request_event_hook\cf4 \strokec4 (\cf5 \strokec5 request\cf4 \strokec4 : \cf5 \strokec5 Request\cf4 \strokec4 ):\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf7 \strokec7 """\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf7 \cb3 \strokec7     \uc0\u1051 \u1086 \u1075 \u1080 \u1088 \u1091 \u1077 \u1090  \u1080 \u1085 \u1092 \u1086 \u1088 \u1084 \u1072 \u1094 \u1080 \u1102  \u1087 \u1077 \u1088 \u1077 \u1076  \u1086 \u1090 \u1087 \u1088 \u1072 \u1074 \u1082 \u1086 \u1081  HTTP-\u1079 \u1072 \u1087 \u1088 \u1086 \u1089 \u1072 .\cf4 \cb1 \strokec4 \
\
\cf7 \cb3 \strokec7     :param request: \uc0\u1054 \u1073 \u1098 \u1077 \u1082 \u1090  \u1079 \u1072 \u1087 \u1088 \u1086 \u1089 \u1072  HTTPX.\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7     """\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf5 \strokec5 logger\cf4 \strokec4 .info(\cf7 \strokec7 f'Make \cf4 \strokec4 \{\cf5 \strokec5 request\cf4 \strokec4 .method\}\cf7 \strokec7  request to \cf4 \strokec4 \{\cf5 \strokec5 request\cf4 \strokec4 .url\}\cf7 \strokec7 '\cf4 \strokec4 )\cb1 \
\
\
\pard\pardeftab720\partightenfactor0

\f0\b \cf2 \cb3 \strokec2 def
\f1\b0 \cf4 \strokec4  \cf5 \strokec5 log_response_event_hook\cf4 \strokec4 (\cf5 \strokec5 response\cf4 \strokec4 : \cf5 \strokec5 Response\cf4 \strokec4 ):\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf7 \strokec7 """\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf7 \cb3 \strokec7     \uc0\u1051 \u1086 \u1075 \u1080 \u1088 \u1091 \u1077 \u1090  \u1080 \u1085 \u1092 \u1086 \u1088 \u1084 \u1072 \u1094 \u1080 \u1102  \u1087 \u1086 \u1089 \u1083 \u1077  \u1087 \u1086 \u1083 \u1091 \u1095 \u1077 \u1085 \u1080 \u1103  HTTP-\u1086 \u1090 \u1074 \u1077 \u1090 \u1072 .\cf4 \cb1 \strokec4 \
\
\cf7 \cb3 \strokec7     :param response: \uc0\u1054 \u1073 \u1098 \u1077 \u1082 \u1090  \u1086 \u1090 \u1074 \u1077 \u1090 \u1072  HTTPX.\cf4 \cb1 \strokec4 \
\cf7 \cb3 \strokec7     """\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf5 \strokec5 logger\cf4 \strokec4 .info(\cb1 \
\cb3         \cf7 \strokec7 f"Got response \cf4 \strokec4 \{\cf5 \strokec5 response\cf4 \strokec4 .status_code\}\cf7 \strokec7  \cf4 \strokec4 \{\cf5 \strokec5 response\cf4 \strokec4 .reason_phrase\}\cf7 \strokec7  from \cf4 \strokec4 \{\cf5 \strokec5 response\cf4 \strokec4 .url\}\cf7 \strokec7 "\cf4 \cb1 \strokec4 \
\cb3     )
\f2 \
}