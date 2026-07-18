%global tl_name emojinames
%global tl_revision 79685

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.1
Release:	%{tl_revision}.1
Summary:	Semantic emoji macros for LuaLaTeX
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/luatex/latex/emojinames
License:	mit
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/emojinames.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/emojinames.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides semantic, self-documenting commands for inserting
color emoji into LuaLaTeX documents. Instead of pasting raw Unicode
emoji, authors write stable keys such as \emoji{status-ok1}, \emoji{gis-
select1} or \emoji{flag-de}. Over 2400 keys -- organized into categories
such as status, logging, GIS, development, UI, flags, and many semantic
alias families -- are mapped onto the Twemoji Mozilla color font via the
HarfBuzz renderer. A complete PDF reference listing every key is
included. LuaLaTeX is required.

