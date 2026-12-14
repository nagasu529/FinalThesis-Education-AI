% ==============================================================================
% bsru-thesis.cls — BSRU Thesis / Thematic Paper LaTeX Class
% Implements BSRU Thesis / Thematic Paper LaTeX Template Specification v0.2
% Engine: XeLaTeX + TH SarabunPSK (no silent fallback to TH Sarabun New)
% ==============================================================================
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{bsru-thesis}[2026/12/02 v0.2 BSRU Thesis and Thematic Paper Class]

% ------------------------------------------------------------------------------
% Key-Value Class Options
% ------------------------------------------------------------------------------
\RequirePackage{kvoptions}
\SetupKeyvalOptions{
  family=bsru,
  prefix=bsru@
}

\DeclareStringOption[thai]{language}         % thai | english
\DeclareStringOption[full]{mode}             % full | proposal
\DeclareStringOption[thematic]{type}         % thematic | thesis
\DeclareStringOption[master]{degreelevel}    % master | doctoral
\DeclareStringOption[0in]{bindingoffset}     % configurable binding offset (default 0in)
\DeclareStringOption[]{parindent}            % default 0.63in (thai) / 0.5in (english)
\DeclareStringOption[topright]{folio}        % topright | topcenter
\DeclareBoolOption[false]{flyleaf}           % optional blank flyleaf before inner cover
\DeclareBoolOption[false]{shownumbers}       % keep major headings unnumbered per BSRU spec

\ProcessKeyvalOptions*

% Base class: book (a4paper, oneside, openany — no accidental blank verso pages)
\LoadClass[a4paper,oneside,openany]{book}

% ------------------------------------------------------------------------------
% Core Packages
% ------------------------------------------------------------------------------
\RequirePackage{etoolbox}
\RequirePackage{calc}
\RequirePackage{geometry}
\RequirePackage{fontspec}
\RequirePackage{indentfirst}
\RequirePackage{setspace}
\RequirePackage{fancyhdr}
\RequirePackage{afterpage}
\RequirePackage{titlesec}
\RequirePackage{tocloft}
\RequirePackage{graphicx}
\RequirePackage{tikz}
\usetikzlibrary{arrows.meta,positioning,shapes.geometric}
\RequirePackage{amsmath,amssymb}
\RequirePackage{booktabs,longtable,tabularx,array,makecell,multirow}
\RequirePackage{caption,subcaption}
\RequirePackage{float}
\RequirePackage{enumitem}
\RequirePackage[hyphens]{url}
\RequirePackage[
  colorlinks=true,
  linkcolor=black,
  citecolor=black,
  urlcolor=blue,
  bookmarks=true,
  bookmarksnumbered=true
]{hyperref}
\RequirePackage{bsru-localization}

% Initialize localization labels
\bsru@setup@labels{\bsru@language}{\bsru@type}

% Helper conditional for Thai vs English profile
\newif\ifbsruthai
\def\bsru@tmp@th{thai}
\ifx\bsru@language\bsru@tmp@th
  \bsruthaifalse
  \bsruthaitrue
\else
  \bsruthaifalse
\fi

\newif\ifbsruproposal
\def\bsru@tmp@prop{proposal}
\ifx\bsru@mode\bsru@tmp@prop
  \bsruproposaltrue
\else
  \bsruproposalfalse
\fi

% ------------------------------------------------------------------------------
% Page Geometry (BSRU Standard: A4, Top 1.5in, Left 1.5in, Bottom 1.0in, Right 1.0in)
% ------------------------------------------------------------------------------
\geometry{
  a4paper,
  top=1.5in,
  bottom=1.0in,
  left=1.5in,
  right=1.0in,
  bindingoffset=\bsru@bindingoffset,
  headheight=22bp,
  headsep=14bp,
  footskip=24bp
}

% ------------------------------------------------------------------------------
% Font Setup (Uniform TH SarabunPSK across ALL families: serif, sans, mono)
% ------------------------------------------------------------------------------
\defaultfontfeatures{Mapping=tex-text}
\IfFileExists{fonts/THSarabunPSK Regular.ttf}{%
  \setmainfont{THSarabunPSK Regular.ttf}[
    Path=fonts/,
    BoldFont={THSarabunPSK Bold.ttf},
    ItalicFont={THSarabunPSK Italic.ttf},
    BoldItalicFont={THSarabunPSK BoldItalic.ttf},
    Script=Thai,
    Ligatures=TeX,
    WordSpace={1,1.2,0.8}
  ]%
  \setsansfont{THSarabunPSK Regular.ttf}[
    Path=fonts/,
    BoldFont={THSarabunPSK Bold.ttf},
    ItalicFont={THSarabunPSK Italic.ttf},
    BoldItalicFont={THSarabunPSK BoldItalic.ttf},
    Script=Thai,
    Ligatures=TeX,
    WordSpace={1,1.2,0.8}
  ]%
  \setmonofont{THSarabunPSK Regular.ttf}[
    Path=fonts/,
    BoldFont={THSarabunPSK Bold.ttf},
    ItalicFont={THSarabunPSK Italic.ttf},
    BoldItalicFont={THSarabunPSK BoldItalic.ttf},
    Script=Thai,
    WordSpace={1,1.0,0.6}
  ]%
}{%
  \IfFontExistsTF{TH SarabunPSK}{%
    \setmainfont{TH SarabunPSK}[Script=Thai, Ligatures=TeX, WordSpace={1,1.2,0.8}]%
    \setsansfont{TH SarabunPSK}[Script=Thai, Ligatures=TeX, WordSpace={1,1.2,0.8}]%
    \setmonofont{TH SarabunPSK}[Script=Thai, WordSpace={1,1.0,0.6}]%
  }{%
    \IfFontExistsTF{TH Sarabun PSK}{%
      \setmainfont{TH Sarabun PSK}[Script=Thai, Ligatures=TeX, WordSpace={1,1.2,0.8}]%
      \setsansfont{TH Sarabun PSK}[Script=Thai, Ligatures=TeX, WordSpace={1,1.2,0.8}]%
      \setmonofont{TH Sarabun PSK}[Script=Thai, WordSpace={1,1.0,0.6}]%
    }{%
      \ClassError{bsru-thesis}{Required font "TH SarabunPSK" (or "TH Sarabun PSK") is not installed}{%
        Install the genuine TH SarabunPSK font files before compiling. Do not substitute TH Sarabun New.%
      }%
    }%
  }%
}

% Thai line-breaking rules for XeTeX
% Zero intra-word stretch prevents Thai words from splitting apart;
% justification uses real inter-word space stretch (WordSpace above).
\XeTeXlinebreaklocale "th"
\XeTeXlinebreakskip = 0pt
\tolerance=800
\emergencystretch=1.5em

% Uniform TH SarabunPSK statistical symbol helpers
\newcommand{\xbar}{\ensuremath{\overline{\text{\textit{X}}}}}

% Scale math font sizes proportionally to TH SarabunPSK optical height (~0.68x)
\DeclareMathSizes{10bp}{7bp}{5.5bp}{5bp}
\DeclareMathSizes{12bp}{8.2bp}{6.2bp}{5bp}
\DeclareMathSizes{13bp}{8.8bp}{6.6bp}{5.2bp}
\DeclareMathSizes{14bp}{9.5bp}{7bp}{5.5bp}
\DeclareMathSizes{16bp}{10.8bp}{8bp}{6.2bp}
\DeclareMathSizes{18bp}{12.2bp}{9bp}{7bp}
\DeclareMathSizes{20bp}{13.5bp}{10bp}{7.5bp}

% ------------------------------------------------------------------------------
% Class-Level Typography in bp (Spec §2: 16bp body, 21bp baseline separation)
% ------------------------------------------------------------------------------
\renewcommand{\normalsize}{%
  \@setfontsize\normalsize{16bp}{21bp}%
  \abovedisplayskip 10bp \@plus 2bp \@minus 4bp
  \abovedisplayshortskip \z@ \@plus 3bp
  \belowdisplayshortskip 6bp \@plus 3bp \@minus 3bp
  \belowdisplayskip \abovedisplayskip
  \let\@listi\@listI
}
\renewcommand{\small}{\@setfontsize\small{14bp}{18bp}}
\renewcommand{\footnotesize}{\@setfontsize\footnotesize{13bp}{17bp}}
\renewcommand{\scriptsize}{\@setfontsize\scriptsize{12bp}{15bp}}
\renewcommand{\tiny}{\@setfontsize\tiny{10bp}{13bp}}
\renewcommand{\large}{\@setfontsize\large{18bp}{23.5bp}}
\renewcommand{\Large}{\@setfontsize\Large{20bp}{26bp}}
\renewcommand{\LARGE}{\@setfontsize\LARGE{22bp}{29bp}}
\renewcommand{\huge}{\@setfontsize\huge{24bp}{31.4bp}}
\renewcommand{\Huge}{\@setfontsize\Huge{28bp}{36bp}}
\normalsize

% Paragraph indentation (Spec §2 & §12: Thai 0.63in, English 0.5in, configurable)
\ifdefempty{\bsru@parindent}{%
  \ifbsruthai
    \setlength{\parindent}{0.63in}%
  \else
    \setlength{\parindent}{0.5in}%
  \fi
}{%
  \setlength{\parindent}{\bsru@parindent}%
}
\setlength{\parskip}{0pt}

% Compatibility helpers & BSRU numbered list formatting
% Numbered items: first line indented, wrapped lines flush left (per BSRU manual & Mrs. example)
\newcounter{none}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\setlist[enumerate,1]{nosep, wide=\parindent, leftmargin=0pt, label=\arabic*.}
\setlist[enumerate,2]{nosep, wide=\dimexpr\parindent+1.5em\relax, leftmargin=0pt, label=\arabic{enumi}.\arabic*}
\setlist[itemize]{nosep, wide=\parindent, leftmargin=0pt}
\graphicspath{{figures/}{latex/figures/}{../figures/}{doc/02_chapters/figures/}}

% ------------------------------------------------------------------------------
% Running Folio & Page Styles (Spec §2, §6, §15.1)
% ------------------------------------------------------------------------------
\fancypagestyle{bsru}{%
  \fancyhf{}%
  \renewcommand{\headrulewidth}{0pt}%
  \renewcommand{\footrulewidth}{0pt}%
  \def\bsru@tmp@center{topcenter}%
  \ifx\bsru@folio\bsru@tmp@center
    \fancyhead[C]{\fontsize{16bp}{21bp}\selectfont\thepage}%
  \else
    \fancyhead[R]{\fontsize{16bp}{21bp}\selectfont\thepage}%
  \fi
}
\fancypagestyle{plain}{%
  \fancyhf{}%
  \renewcommand{\headrulewidth}{0pt}%
  \renewcommand{\footrulewidth}{0pt}%
  % Folio hidden on chapter first pages by default (configurable)
}
\pagestyle{bsru}

% Override \frontmatter and \mainmatter for BSRU pagination rules
\renewcommand{\frontmatter}{%
  \cleardoublepage
  \@mainmatterfalse
  \ifbsruthai
    \pagenumbering{thaialph}%
  \else
    \pagenumbering{roman}%
  \fi
  \pagestyle{bsru}%
}

\renewcommand{\mainmatter}{%
  \cleardoublepage
  \@mainmattertrue
  \pagenumbering{arabic}%
  \setcounter{page}{1}%
  \pagestyle{bsru}%
}

% ------------------------------------------------------------------------------
% Chapter & Section Headings (Spec §2 & §7)
% - Chapter: 24bp bold, centered, two lines, 31.4bp baseline separation
% - Major heading (\section): 18bp bold, flush left, unnumbered, 1-line gap (21bp)
% - Secondary heading (\subsection): 16bp bold, indented (\parindent)
% - Lower heading (\subsubsection): 16bp bold, indented
% - Unnumbered sections still appear in TOC without unwanted numbers (Spec §6)
% ------------------------------------------------------------------------------
\ifbsru@shownumbers
  \setcounter{secnumdepth}{2}
\else
  \setcounter{secnumdepth}{0}
\fi
\setcounter{tocdepth}{1}

\renewcommand{\chaptername}{\bsru@chaptername}
\renewcommand{\contentsname}{\bsru@contentsname}
\renewcommand{\listfigurename}{\bsru@lofname}
\renewcommand{\listtablename}{\bsru@lotname}
\renewcommand{\bibname}{\bsru@bibname}

\titleformat{\chapter}[display]
  {\normalfont\fontsize{24bp}{31.4bp}\selectfont\bfseries\centering}
  {\bsru@chaptername\ \thechapter}{0bp}
  {}
\titlespacing*{\chapter}{0pt}{0bp}{21bp}

\titleformat{\section}
  {\normalfont\fontsize{18bp}{23.5bp}\selectfont\bfseries\raggedright}
  {\ifbsru@shownumbers\thesection\hspace{0.5em}\fi}{0pt}{}
\titlespacing*{\section}{0pt}{21bp}{6bp}

\titleformat{\subsection}
  {\normalfont\fontsize{16bp}{21bp}\selectfont\bfseries\raggedright}
  {\ifbsru@shownumbers\thesubsection\hspace{0.5em}\fi}{0pt}{}
\titlespacing*{\subsection}{\parindent}{12bp}{4bp}

\titleformat{\subsubsection}
  {\normalfont\fontsize{16bp}{21bp}\selectfont\bfseries\raggedright}
  {}{0pt}{}
\titlespacing*{\subsubsection}{\parindent}{8bp}{2bp}

% ------------------------------------------------------------------------------
% Figures & Tables Captions (Spec §8)
% - Figures: caption below, centered, label+number bold, title regular 16bp, no colon
% - Tables: caption above, left-aligned, label+number bold, title regular 16bp, no colon
% ------------------------------------------------------------------------------
\DeclareCaptionFont{bsrubody}{\fontsize{16bp}{21bp}\selectfont}
\captionsetup{
  font=bsrubody,
  labelfont=bf,
  textfont=normalfont,
  labelsep=space
}
\captionsetup[figure]{
  name=\bsru@figurename,
  position=bottom,
  justification=centering
}
\captionsetup[table]{
  name=\bsru@tablename,
  position=top,
  justification=raggedright,
  singlelinecheck=false
}

% Source attribution below figure caption (not included in LOF)
\newcommand{\bsrusource}[1]{%
  \par\vspace{4bp}{\fontsize{16bp}{21bp}\selectfont\centering \bsru@sourcelabel #1\par}%
}

% Multipage longtable continuation caption helper (no duplicate LOT entry)
\newcommand{\bsrutablecontcaption}{%
  \caption*{\textbf{\bsru@tablename\ \thetable\ \bsru@tablecontlabel}}%
}

% ------------------------------------------------------------------------------
% Metadata Storage Commands (Spec §3, §4, §5, §11)
% ------------------------------------------------------------------------------
\newcommand{\bsru@title@th}{}
\newcommand{\bsru@title@en}{}
\newcommand{\bsru@author@th}{}
\newcommand{\bsru@author@th@full}{}
\newcommand{\bsru@author@en}{}
\newcommand{\bsru@author@en@full}{}
\newcommand{\bsru@degree@th}{}
\newcommand{\bsru@degree@en}{}
\newcommand{\bsru@program@th}{}
\newcommand{\bsru@program@en}{}
\newcommand{\bsru@faculty@th}{}
\newcommand{\bsru@faculty@en}{}
\newcommand{\bsru@university@th}{มหาวิทยาลัยราชภัฏบ้านสมเด็จเจ้าพระยา}
\newcommand{\bsru@university@en}{Bansomdejchaopraya Rajabhat University}
\newcommand{\bsru@year@be}{}
\newcommand{\bsru@year@ce}{}
\newcommand{\bsru@advisor@th}{}
\newcommand{\bsru@advisor@en}{}
\newcommand{\bsru@coadvisor@th}{}
\newcommand{\bsru@coadvisor@en}{}
\newcommand{\bsru@coadvisor@two@th}{}
\newcommand{\bsru@coadvisor@two@en}{}
\newcommand{\bsru@dean@th}{............................................................}
\newcommand{\bsru@dean@en}{............................................................}
\newcommand{\bsru@dean@role@th}{คณบดีบัณฑิตวิทยาลัย}
\newcommand{\bsru@dean@role@en}{Dean of Graduate School}
\newcommand{\bsru@studentid}{}
\newcommand{\bsru@committee@rows}{}

\newcommand{\bsrutitleth}[1]{\gdef\bsru@title@th{#1}}
\newcommand{\bsrutitleen}[1]{\gdef\bsru@title@en{#1}}
\newcommand{\bsruauthorth}[1]{\gdef\bsru@author@th{#1}}
\newcommand{\bsruauthorthfull}[1]{\gdef\bsru@author@th@full{#1}}
\newcommand{\bsruauthoren}[1]{\gdef\bsru@author@en{#1}}
\newcommand{\bsruauthorenfull}[1]{\gdef\bsru@author@en@full{#1}}
\newcommand{\bsrudegreeth}[1]{\gdef\bsru@degree@th{#1}}
\newcommand{\bsrudegreeen}[1]{\gdef\bsru@degree@en{#1}}
\newcommand{\bsruprogramth}[1]{\gdef\bsru@program@th{#1}}
\newcommand{\bsruprogramen}[1]{\gdef\bsru@program@en{#1}}
\newcommand{\bsrufacultyth}[1]{\gdef\bsru@faculty@th{#1}}
\newcommand{\bsrufacultyen}[1]{\gdef\bsru@faculty@en{#1}}
\newcommand{\bsruyearbe}[1]{\gdef\bsru@year@be{#1}}
\newcommand{\bsruyearce}[1]{\gdef\bsru@year@ce{#1}}
\newcommand{\bsruadvisorth}[1]{\gdef\bsru@advisor@th{#1}}
\newcommand{\bsruadvisoren}[1]{\gdef\bsru@advisor@en{#1}}
\newcommand{\bsrucoadvisorth}[1]{\gdef\bsru@coadvisor@th{#1}}
\newcommand{\bsrucoadvisoren}[1]{\gdef\bsru@coadvisor@en{#1}}
\newcommand{\bsrucoadvisortwoth}[1]{\gdef\bsru@coadvisor@two@th{#1}}
\newcommand{\bsrucoadvisortwoen}[1]{\gdef\bsru@coadvisor@two@en{#1}}
\newcommand{\bsrudeanth}[1]{\gdef\bsru@dean@th{#1}}
\newcommand{\bsrudeanen}[1]{\gdef\bsru@dean@en{#1}}
\newcommand{\bsrudeanroleth}[1]{\gdef\bsru@dean@role@th{#1}}
\newcommand{\bsrudeanroleen}[1]{\gdef\bsru@dean@role@en{#1}}
\newcommand{\bsrustudentid}[1]{\gdef\bsru@studentid{#1}}
\newcommand{\bsrucommitteerows}[1]{\gdef\bsru@committee@rows{#1}}

% Helper for a dotted signature line + parenthesised name (blank -> matching dotfill)
\newcommand{\bsrusignatureline}{%
  \makebox[6.4cm]{\dotfill}%
}
\newcommand{\bsrunameparen}[1]{%
  \edef\bsru@tmp@name{#1}%
  \ifdefempty{\bsru@tmp@name}{(\makebox[6.0cm]{\dotfill})}{(#1)}%
}

% Helper for a committee signature row: \bsrucommitteemember{Name or empty}{Role}
\newcommand{\bsrucommitteemember}[2]{%
  \bsrusignatureline & #2 \\
  \bsrunameparen{#1} & \\[18bp]
}

% ------------------------------------------------------------------------------
% Cover Page Generators (Spec §3 & §15.3)
% ------------------------------------------------------------------------------
\newcommand{\makebsruflyleaf}{%
  \clearpage
  \thispagestyle{empty}%
  \mbox{}%
  \clearpage
}

% Thai Inner Cover (Spec §3.1 & §15.3: 22/20/18 bp regular, anchors ~0.16H / ~0.46H / ~0.69H)
\newcommand{\makebsrucoverth}{%
  \clearpage
  \thispagestyle{empty}%
  \begingroup
  \centering
  \vspace*{62bp}% ~134bp from top of A4 (72bp top margin + 62bp)
  {\fontsize{22bp}{29bp}\selectfont \bsru@title@th\par}%
  \vfill
  {\fontsize{20bp}{26bp}\selectfont \bsru@author@th\par}%
  \vfill
  {\fontsize{18bp}{23.5bp}\selectfont
    \bsru@doctype@th นี้เป็นส่วนหนึ่งของการศึกษาตามหลักสูตร\bsru@degree@th\par
    สาขาวิชา\bsru@program@th\par
    ปีการศึกษา \bsru@year@be\par
    ลิขสิทธิ์ของ\bsru@university@th\par
  }%
  \vspace*{72bp}% keeps copyright within observed 75-83% H envelope
  \endgroup
  \clearpage
}

% English Paired Inner Cover (Spec §3.2: 22/20/18 bp regular, UPPERCASE title & author)
\newcommand{\makebsrucoverenpaired}{%
  \clearpage
  \thispagestyle{empty}%
  \begingroup
  \centering
  \vspace*{62bp}%
  {\fontsize{22bp}{29bp}\selectfont \MakeUppercase{\bsru@title@en}\par}%
  \vfill
  {\fontsize{20bp}{26bp}\selectfont \MakeUppercase{\bsru@author@en}\par}%
  \vfill
  {\fontsize{18bp}{23.5bp}\selectfont
    A \bsru@doctype@en\ submitted in partial fulfillment of the requirements\par
    for \bsru@degree@en\ in \bsru@program@en\par
    Academic Year \bsru@year@ce\par
    Copyright of \bsru@university@en\par
  }%
  \vspace*{72bp}%
  \endgroup
  \clearpage
}

% English Standalone Full Cover (Spec §3.3: 24 bold / 22 bold / 18 reg+bold / 18 bold)
\newcommand{\makebsrucoverenstandalone}{%
  \clearpage
  \thispagestyle{empty}%
  \begingroup
  \centering
  \vspace*{52bp}%
  {\fontsize{24bp}{31.4bp}\selectfont\bfseries \bsru@title@en\par}%
  \vfill
  {\fontsize{22bp}{29bp}\selectfont\bfseries \bsru@author@en\par}%
  \vfill
  {\fontsize{18bp}{23.5bp}\selectfont
    A \textbf{\bsru@doctype@en@cap} Submitted in Partial Fulfillment of the Requirements\par
    for the Degree of \textbf{\bsru@degree@en}\par
    Program in \textbf{\bsru@program@en}\par
    Academic Year \bsru@year@ce\par
  }%
  \vspace*{24bp}%
  {\fontsize{18bp}{23.5bp}\selectfont\bfseries Copyright of \bsru@university@en\par}%
  \vspace*{54bp}%
  \endgroup
  \clearpage
}

% English Proposal Cover (Spec §3.4: 24 bold heading, 20 bold left-aligned fields)
\newcommand{\makebsrucoverenproposal}{%
  \clearpage
  \thispagestyle{empty}%
  \begingroup
  \def\bsru@tmp@doc{doctoral}%
  {\centering\fontsize{24bp}{31.4bp}\selectfont\bfseries
    \ifx\bsru@degreelevel\bsru@tmp@doc Doctoral \else Master \fi
    \bsru@doctype@en@cap\ Proposal\par}%
  \vspace*{48bp}%
  \noindent{\fontsize{20bp}{26bp}\selectfont\bfseries
  \begin{tabular}{@{}p{108bp}@{}p{\linewidth-108bp}@{}}
    Research Title & \bsru@title@en \\[18bp]
    Major Advisor & \bsru@advisor@en \\[8bp]
    \ifdefempty{\bsru@coadvisor@en}{}{Co-advisor & \bsru@coadvisor@en \\[8bp]}%
    \ifdefempty{\bsru@coadvisor@two@en}{}{Co-advisor & \bsru@coadvisor@two@en \\[8bp]}%
    Presented by & \bsru@author@en \\[8bp]
    \ifdefempty{\bsru@studentid}{}{Student ID & \bsru@studentid \\[8bp]}%
    Degree & \bsru@degree@en \\[8bp]
    Programme & \bsru@program@en \\[8bp]
    Academic Year & \bsru@year@ce \\
  \end{tabular}}%
  \endgroup
  \clearpage
}

\newcommand{\makebsrucover}{%
  \ifbsru@flyleaf
    \makebsruflyleaf
  \fi
  \ifbsruthai
    \makebsrucoverth
    \makebsrucoverenpaired
  \else
    \ifbsruproposal
      \makebsrucoverenproposal
    \else
      \makebsrucoverenstandalone
    \fi
  \fi
}

% ------------------------------------------------------------------------------
% Approval Page Generator (Spec §4 & §15.4)
% ------------------------------------------------------------------------------
\newcommand{\makebsruapproval}{%
  \clearpage
  \thispagestyle{empty}%
  \begingroup
  \ifbsruthai
    % Thai approval page: 18bp bold two-column metadata, approval paragraph, Dean, Committee, Copyright
    \noindent{\fontsize{18bp}{23.5bp}\selectfont\bfseries
    \begin{tabular}{@{}p{126bp}@{}>{\raggedright\arraybackslash}p{\linewidth-126bp}@{}}
      ชื่อเรื่อง & \bsru@title@th \\
      ชื่อผู้วิจัย & \ifdefempty{\bsru@author@th@full}{\bsru@author@th}{\bsru@author@th@full} \\
      สาขาวิชา & \bsru@program@th \\
      อาจารย์ที่ปรึกษาหลัก & \bsru@advisor@th \\
      \ifdefempty{\bsru@coadvisor@th}{}{อาจารย์ที่ปรึกษาร่วม & \bsru@coadvisor@th \\}%
      \ifdefempty{\bsru@coadvisor@two@th}{}{อาจารย์ที่ปรึกษาร่วม & \bsru@coadvisor@two@th \\}%
    \end{tabular}}%
    \par\vspace{21bp}%
    {\fontsize{16bp}{21bp}\selectfont
      \hspace*{\parindent}\bsru@university@th\ อนุมัติให้นับ\bsru@doctype@th ฉบับนี้เป็นส่วนหนึ่งของการศึกษาตามหลักสูตร\bsru@degree@th\ สาขาวิชา\bsru@program@th\par
    }%
    \vspace{28bp}%
    \begin{flushright}
      {\fontsize{16bp}{21bp}\selectfont
      \begin{tabular}{@{}c@{\hspace{12bp}}>{\raggedright\arraybackslash}p{4.6cm}@{}}
        \bsrusignatureline & \bsru@dean@role@th \\
        \bsrunameparen{\bsru@dean@th} & \\
      \end{tabular}}
    \end{flushright}
    \vspace{16bp}%
    \noindent{\fontsize{16bp}{21bp}\selectfont\bfseries คณะกรรมการสอบ\bsru@doctype@th\par}%
    \vspace{18bp}%
    \begin{flushright}
      {\fontsize{16bp}{21bp}\selectfont
      \begin{tabular}{@{}c@{\hspace{12bp}}>{\raggedright\arraybackslash}p{4.6cm}@{}}
        \ifdefempty{\bsru@committee@rows}{%
          \bsrucommitteemember{}{ประธานกรรมการ}%
          \bsrucommitteemember{}{กรรมการ}%
          \bsrucommitteemember{}{กรรมการและเลขานุการ}%
        }{%
          \bsru@committee@rows
        }%
      \end{tabular}}
    \end{flushright}
    \vfill
    {\centering\fontsize{16bp}{21bp}\selectfont\bfseries
      ลิขสิทธิ์ของ\bsru@university@th\par
    }%
  \else
    % English approval page (Spec §4 & §15.4 p.138)
    \noindent{\fontsize{16bp}{21bp}\selectfont
    \begin{tabular}{@{}p{135bp}@{}>{\raggedright\arraybackslash}p{\linewidth-135bp}@{}}
      \textbf{\bsru@doctype@en@cap} & \bsru@title@en \\
      \textbf{Author} & \bsru@author@en \\
      \textbf{Program} & \bsru@program@en \\
      \textbf{Chairman Supervisor} & \bsru@advisor@en \\
      \ifdefempty{\bsru@coadvisor@en}{}{\textbf{Advisor Committee} & \bsru@coadvisor@en \\}%
    \end{tabular}}%
    \par\vspace{8bp}\noindent\rule{\linewidth}{0.6pt}\par\vspace{16bp}%
    {\fontsize{16bp}{21bp}\selectfont
      \bsru@university@en\ has approved this \bsru@doctype@en\ in partial fulfillment of the requirements for the degree of \bsru@degree@en\ in \bsru@program@en.\par
    }%
    \vspace{28bp}%
    \begin{flushright}
      {\fontsize{16bp}{21bp}\selectfont
      \begin{tabular}{@{}c@{\hspace{12bp}}>{\raggedright\arraybackslash}p{4.8cm}@{}}
        \bsrusignatureline & \bsru@dean@role@en \\
        \bsrunameparen{\bsru@dean@en} & \\
      \end{tabular}}
    \end{flushright}
    \vspace{14bp}%
    \noindent{\fontsize{16bp}{21bp}\selectfont\bfseries Committees:\par}%
    \vspace{16bp}%
    \begin{flushright}
      {\fontsize{16bp}{21bp}\selectfont
      \begin{tabular}{@{}c@{\hspace{12bp}}>{\raggedright\arraybackslash}p{4.8cm}@{}}
        \ifdefempty{\bsru@committee@rows}{%
          \bsrucommitteemember{}{Chairman}%
          \bsrucommitteemember{}{Committee}%
          \bsrucommitteemember{}{Committee and Secretary}%
        }{%
          \bsru@committee@rows
        }%
      \end{tabular}}
    \end{flushright}
    \vfill
    {\centering\fontsize{16bp}{21bp}\selectfont\bfseries
      Copyright of \bsru@university@en\par
    }%
  \fi
  \endgroup
  \clearpage
}

% ------------------------------------------------------------------------------
% Abstract & Acknowledgement Environments (Spec §5 & §15.4)
% ------------------------------------------------------------------------------
\newenvironment{bsruabstractth}[1]{%
  \def\bsru@kw@th{#1}%
  \clearpage
  \phantomsection
  \addcontentsline{toc}{chapter}{\bsru@abstractthname}%
  \noindent{\fontsize{16bp}{21bp}\selectfont\bfseries
  \begin{tabular}{@{}p{126bp}@{}>{\raggedright\arraybackslash}p{\linewidth-126bp}@{}}
    ชื่อเรื่อง & \bsru@title@th \\
    ชื่อผู้วิจัย & \ifdefempty{\bsru@author@th@full}{\bsru@author@th}{\bsru@author@th@full} \\
    สาขาวิชา & \bsru@program@th \\
    อาจารย์ที่ปรึกษาหลัก & \bsru@advisor@th \\
    \ifdefempty{\bsru@coadvisor@th}{}{อาจารย์ที่ปรึกษาร่วม & \bsru@coadvisor@th \\}%
    ปีการศึกษา & \bsru@year@be \\
  \end{tabular}}%
  \par\vspace{10bp}%
  {\centering\fontsize{16bp}{21bp}\selectfont\bfseries \bsru@abstractthname\par}%
  \vspace{8bp}%
  \fontsize{16bp}{21bp}\selectfont
}{%
  \par\vspace{10bp}%
  \hspace*{\parindent}\textbf{คำสำคัญ :} \bsru@kw@th\par
  \clearpage
}

\newenvironment{bsruabstracten}[1]{%
  \def\bsru@kw@en{#1}%
  \clearpage
  \phantomsection
  \addcontentsline{toc}{chapter}{Abstract}%
  \begingroup
  \XeTeXlinebreaklocale "en"%
  \XeTeXlinebreakskip=0pt\relax
  \noindent{\fontsize{16bp}{21bp}\selectfont
  \begin{tabular}{@{}p{108bp}@{}>{\raggedright\arraybackslash}p{\linewidth-108bp}@{}}
    \ifbsruproposal\else\textbf{Title} & \textbf{\bsru@title@en} \\\fi
    \textbf{Author} & \textbf{\ifdefempty{\bsru@author@en@full}{\bsru@author@en}{\bsru@author@en@full}} \\
    \textbf{Program} & \textbf{\bsru@program@en} \\
    \textbf{Major Advisor} & \textbf{\bsru@advisor@en} \\
    \ifdefempty{\bsru@coadvisor@en}{}{\textbf{Co-advisor} & \textbf{\bsru@coadvisor@en} \\}%
    \textbf{Academic Year} & \textbf{\bsru@year@ce} \\
  \end{tabular}}%
  \par\vspace{10bp}%
  {\centering\fontsize{16bp}{21bp}\selectfont\bfseries \bsru@abstractenname\par}%
  \vspace{8bp}%
  \fontsize{16bp}{21bp}\selectfont
}{%
  \par\vspace{10bp}%
  \hspace*{\parindent}\textbf{Keywords :} \bsru@kw@en\par
  \endgroup
  \clearpage
}

\newenvironment{bsruacknowledgement}{%
  \clearpage
  \phantomsection
  \addcontentsline{toc}{chapter}{\bsru@ackname}%
  \ifbsruthai
    {\centering\fontsize{18bp}{23.5bp}\selectfont\bfseries \bsru@ackname\par}%
  \else
    {\centering\fontsize{24bp}{31.4bp}\selectfont\bfseries \bsru@ackname\par}%
  \fi
  \vspace{21bp}%
  \fontsize{16bp}{21bp}\selectfont
}{%
  \par\vspace{21bp}%
  \begin{flushright}
    \ifbsruthai \bsru@author@th \else \bsru@author@en \fi
  \end{flushright}
  \clearpage
}

% ------------------------------------------------------------------------------
% TOC, LOF, LOT Formatting (Spec §6 & §15.4)
% ------------------------------------------------------------------------------
\renewcommand{\cftdot}{.}
\renewcommand{\cftdotsep}{1.5}
\renewcommand{\cftchapleader}{\cftdotfill{\cftdotsep}}
\renewcommand{\cftsecleader}{\cftdotfill{\cftdotsep}}
\renewcommand{\cftsubsecleader}{\cftdotfill{\cftdotsep}}

\ifbsruthai
  \renewcommand{\cfttoctitlefont}{\hspace*{\fill}\fontsize{18bp}{23.5bp}\selectfont\bfseries}
  \renewcommand{\cftaftertoctitle}{\hspace*{\fill}\mbox{}\par\vspace{8bp}\noindent\hfill{\fontsize{16bp}{21bp}\selectfont\bfseries \bsru@pagelabel}}
  \renewcommand{\cftloftitlefont}{\hspace*{\fill}\fontsize{18bp}{23.5bp}\selectfont\bfseries}
  \renewcommand{\cftafterloftitle}{\hspace*{\fill}\mbox{}\par\vspace{8bp}\noindent{\fontsize{16bp}{21bp}\selectfont\bfseries \bsru@figurename\hfill\bsru@pagelabel}}
  \renewcommand{\cftlottitlefont}{\hspace*{\fill}\fontsize{18bp}{23.5bp}\selectfont\bfseries}
  \renewcommand{\cftafterlottitle}{\hspace*{\fill}\mbox{}\par\vspace{8bp}\noindent{\fontsize{16bp}{21bp}\selectfont\bfseries \bsru@tablename\hfill\bsru@pagelabel}}
\else
  \renewcommand{\cfttoctitlefont}{\hspace*{\fill}\fontsize{24bp}{31.4bp}\selectfont\bfseries}
  \renewcommand{\cftaftertoctitle}{\hspace*{\fill}\mbox{}\par\vspace{8bp}\noindent\hfill{\fontsize{16bp}{21bp}\selectfont\bfseries \bsru@pagelabel}}
  \renewcommand{\cftloftitlefont}{\hspace*{\fill}\fontsize{24bp}{31.4bp}\selectfont\bfseries}
  \renewcommand{\cftafterloftitle}{\hspace*{\fill}\mbox{}\par\vspace{8bp}\noindent{\fontsize{16bp}{21bp}\selectfont\bfseries \bsru@figurename\hfill\bsru@pagelabel}}
  \renewcommand{\cftlottitlefont}{\hspace*{\fill}\fontsize{24bp}{31.4bp}\selectfont\bfseries}
  \renewcommand{\cftafterlottitle}{\hspace*{\fill}\mbox{}\par\vspace{8bp}\noindent{\fontsize{16bp}{21bp}\selectfont\bfseries \bsru@tablename\hfill\bsru@pagelabel}}
\fi

\setlength{\cftbeforetoctitleskip}{0bp}
\setlength{\cftaftertoctitleskip}{8bp}
\setlength{\cftbeforeloftitleskip}{0bp}
\setlength{\cftafterloftitleskip}{8bp}
\setlength{\cftbeforelottitleskip}{0bp}
\setlength{\cftafterlottitleskip}{8bp}

\renewcommand{\cftchapfont}{\fontsize{16bp}{21bp}\selectfont\bfseries}
\renewcommand{\cftchappagefont}{\fontsize{16bp}{21bp}\selectfont\bfseries}
\renewcommand{\cftsecfont}{\fontsize{16bp}{21bp}\selectfont}
\renewcommand{\cftsecpagefont}{\fontsize{16bp}{21bp}\selectfont}
\renewcommand{\cftsubsecfont}{\fontsize{16bp}{21bp}\selectfont}
\renewcommand{\cftsubsecpagefont}{\fontsize{16bp}{21bp}\selectfont}
\renewcommand{\cftfigfont}{\fontsize{16bp}{21bp}\selectfont}
\renewcommand{\cftfigpagefont}{\fontsize{16bp}{21bp}\selectfont}
\renewcommand{\cfttabfont}{\fontsize{16bp}{21bp}\selectfont}
\renewcommand{\cfttabpagefont}{\fontsize{16bp}{21bp}\selectfont}

\renewcommand{\cftchappresnum}{}
\setlength{\cftchapnumwidth}{1.8em}
\setlength{\cftsecindent}{2.8em}
\setlength{\cftsubsecindent}{4.4em}
\setlength{\cftsecnumwidth}{0pt}
\setlength{\cftsubsecnumwidth}{0pt}
\setlength{\cftbeforechapskip}{4bp}

% Insert "บทที่" / "Chapter" group header in TOC before numbered chapters (per BSRU manual & Mrs.)
\newcommand{\bsrutocchapterheader}{%
  \addtocontents{toc}{\protect\vspace{4bp}\protect\noindent{\protect\fontsize{16bp}{21bp}\protect\selectfont\protect\bfseries\bsru@chaptername}\protect\par}%
  \addtocontents{toc}{\protect\setlength{\protect\cftchapindent}{1.2em}}%
}
\newcommand{\bsrutocresetindent}{%
  \addtocontents{toc}{\protect\setlength{\protect\cftchapindent}{0pt}}%
}

% TOC/LOF/LOT wrappers with continuation headers on subsequent pages
\newif\ifbsru@in@toc
\newcommand{\bsru@toc@cont@header}{%
  \ifbsru@in@toc
    \begingroup
    \leftskip=0pt \rightskip=0pt \parindent=0pt
    \noindent\makebox[\textwidth][c]{\fontsize{18bp}{23.5bp}\selectfont\bfseries \bsru@contentscontname}\par
    \vspace{4bp}%
    \noindent\makebox[\textwidth][r]{\fontsize{16bp}{21bp}\selectfont\bfseries \bsru@pagelabel}\par
    \vspace{6bp}%
    \endgroup
    \afterpage{\bsru@toc@cont@header}%
  \fi
}
\newcommand{\bsrutableofcontents}{%
  \clearpage
  \phantomsection
  \addcontentsline{toc}{chapter}{\bsru@contentsname}%
  \begingroup
  \let\ps@plain\ps@bsru
  \bsru@in@toctrue
  \afterpage{\bsru@toc@cont@header}%
  \tableofcontents
  \bsru@in@tocfalse
  \endgroup
  \clearpage
}

\newif\ifbsru@in@lof
\newcommand{\bsru@lof@cont@header}{%
  \ifbsru@in@lof
    \begingroup
    \leftskip=0pt \rightskip=0pt \parindent=0pt
    \noindent\makebox[\textwidth][c]{\fontsize{18bp}{23.5bp}\selectfont\bfseries \bsru@lofcontname}\par
    \vspace{4bp}%
    \noindent{\fontsize{16bp}{21bp}\selectfont\bfseries \bsru@figurename\hfill\bsru@pagelabel}\par
    \vspace{6bp}%
    \endgroup
    \afterpage{\bsru@lof@cont@header}%
  \fi
}

\newif\ifbsru@in@lot
\newcommand{\bsru@lot@cont@header}{%
  \ifbsru@in@lot
    \begingroup
    \leftskip=0pt \rightskip=0pt \parindent=0pt
    \noindent\makebox[\textwidth][c]{\fontsize{18bp}{23.5bp}\selectfont\bfseries \bsru@lotcontname}\par
    \vspace{4bp}%
    \noindent{\fontsize{16bp}{21bp}\selectfont\bfseries \bsru@tablename\hfill\bsru@pagelabel}\par
    \vspace{6bp}%
    \endgroup
    \afterpage{\bsru@lot@cont@header}%
  \fi
}

\newcommand{\bsrulistoffigures}{%
  \clearpage
  \phantomsection
  \addcontentsline{toc}{chapter}{\bsru@lofname}%
  \begingroup
  \let\ps@plain\ps@bsru
  \bsru@in@loftrue
  \afterpage{\bsru@lof@cont@header}%
  \listoffigures
  \bsru@in@loffalse
  \endgroup
  \clearpage
}

\newcommand{\bsrulistoftables}{%
  \clearpage
  \phantomsection
  \addcontentsline{toc}{chapter}{\bsru@lotname}%
  \begingroup
  \let\ps@plain\ps@bsru
  \bsru@in@lottrue
  \afterpage{\bsru@lot@cont@header}%
  \listoftables
  \bsru@in@lotfalse
  \endgroup
  \clearpage
}

% Emit LOT then LOF (matches BSRU manual & Mrs. example)
\newcommand{\bsrufrontlists}{%
  \bsrulistoftables
  \bsrulistoffigures
}

% ------------------------------------------------------------------------------
% Bibliography Styling (APA 7th, NO [Author, Year] brackets, Thai before English)
% ------------------------------------------------------------------------------
\newenvironment{bsrubibliographyenv}{%
  \bsrutocresetindent
  \clearpage
  \phantomsection
  \addcontentsline{toc}{chapter}{\bsru@bibname}%
  \begingroup
  \ifbsruthai
    {\centering\fontsize{20bp}{26bp}\selectfont\bfseries \bsru@bibname\par}%
  \else
    {\centering\fontsize{24bp}{31.4bp}\selectfont\bfseries \bsru@bibname\par}%
  \fi
  \vspace{18bp}%
  \fontsize{16bp}{21bp}\selectfont\raggedright\sloppy
  \begin{list}{}{\setlength{\leftmargin}{36bp}\setlength{\itemindent}{-36bp}\setlength{\itemsep}{4bp}\setlength{\parsep}{0pt}\setlength{\topsep}{0pt}}%
}{%
  \end{list}%
  \endgroup
  \clearpage
}

\newcommand{\bsrubibliography}[2][apalike]{%
  \bsrutocresetindent
  \clearpage
  \phantomsection
  \addcontentsline{toc}{chapter}{\bsru@bibname}%
  \begingroup
  \ifbsruthai
    \titleformat{\chapter}[display]
      {\normalfont\fontsize{20bp}{26bp}\selectfont\bfseries\centering}
      {}{0bp}{}
  \else
    \titleformat{\chapter}[display]
      {\normalfont\fontsize{24bp}{31.4bp}\selectfont\bfseries\centering}
      {}{0bp}{}
  \fi
  \titlespacing*{\chapter}{0pt}{0bp}{21bp}
  \setlength{\bibindent}{36bp}%
  \renewenvironment{thebibliography}[1]{%
    \chapter*{\bsru@bibname}%
    \list{}{\leftmargin 36bp \itemindent -36bp \itemsep 4bp \parsep 0pt}%
    \fontsize{16bp}{21bp}\selectfont\sloppy
  }{\endlist}%
  \bibliographystyle{#1}%
  \bibliography{#2}%
  \endgroup
  \clearpage
}

% ------------------------------------------------------------------------------
% Appendix Dividers & Researcher Profile (Spec §10 & §15.4)
% ------------------------------------------------------------------------------
\newcommand{\bsruappendixgroup}{%
  \bsrutocresetindent
  \clearpage
  \appendix
  \phantomsection
  \addcontentsline{toc}{chapter}{\bsru@appendixgroupname}%
  \vspace*{\fill}%
  \begin{center}
    \ifbsruthai
      {\fontsize{28bp}{36bp}\selectfont\bfseries \bsru@appendixgroupname\par}%
    \else
      {\fontsize{24bp}{31.4bp}\selectfont\bfseries \bsru@appendixgroupname\par}%
    \fi
  \end{center}
  \vspace*{\fill}%
  \clearpage
}

\newcommand{\bsruappendix}[2]{%
  % #1 = letter (e.g. ก or A), #2 = appendix title
  \clearpage
  \phantomsection
  \addcontentsline{toc}{section}{#1\hspace{0.8em}#2}%
  \vspace*{\fill}%
  \begin{center}
    \ifbsruthai
      {\fontsize{28bp}{36bp}\selectfont\bfseries \bsru@appendixprefix\ #1\par}%
      \vspace{10bp}%
      {\fontsize{28bp}{36bp}\selectfont\bfseries #2\par}%
    \else
      {\fontsize{24bp}{31.4bp}\selectfont\bfseries \bsru@appendixprefix\ #1\par}%
      \vspace{14bp}%
      {\fontsize{20bp}{26bp}\selectfont\bfseries #2\par}%
    \fi
  \end{center}
  \vspace*{\fill}%
  \clearpage
}

\newenvironment{bsruprofile}{%
  \bsrutocresetindent
  \clearpage
  \phantomsection
  \addcontentsline{toc}{chapter}{\bsru@profilename}%
  \ifbsruthai
    {\centering\fontsize{20bp}{26bp}\selectfont\bfseries \bsru@profilename\par}%
  \else
    {\centering\fontsize{24bp}{31.4bp}\selectfont\bfseries \bsru@profilename\par}%
  \fi
  \vspace{21bp}%
  \fontsize{16bp}{21bp}\selectfont
}{%
  \clearpage
}

\endinput
