# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           pongo2
%define go_import_path  github.com/flosch/pongo2/v4

Name:           go-github-flosch-pongo2-v4
Version:        4.0.2
Release:        %autorelease
Summary:        Is a Django-syntax like template-engine Blog posts about pongo2 (including introduction and migration): https://www.florian-schlachter.de/?tag=pongo2 Complete documentation on the template language: https://docs.djangoproject.com/en/dev/topics/templates/ Try out pongo2 live in the pongo2 playground: https://www.florian-schlachter.de/pongo2/ Make sure to read README.md in the repository as well
License:        MIT
URL:            https://github.com/flosch/pongo2
#!RemoteAsset:  sha256:852d60e1c4184fcf789ff3201642fa3b8325e749f215a54cac189ad9958fd6cb
Source0:        https://github.com/flosch/pongo2/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Go 1.27 vet rejects upstream code and tests.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(gopkg.in/check.v1)

%description
pongo (https://en.wikipedia.org/wiki/Pongo_%28genus%29)2

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
