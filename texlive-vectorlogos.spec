%global tl_name vectorlogos
%global tl_revision 73069

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.1.3
Release:	%{tl_revision}.1
Summary:	Vectorial logos (GeoGebra, Emacs, Scratch, ...) with inline support
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/vectorlogos
License:	lppl1.3c cc-by-3 cc-by-4 other-free gpl2
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/vectorlogos.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/vectorlogos.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
With this package you can insert vectorial logos of some 'classic'
software. The format of the logos is pdf. The package provides macros to
insert them inline, with automatic height and alignment.

