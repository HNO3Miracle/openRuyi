# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           ace
%define go_import_path  github.com/yosssi/ace

Name:           go-github-yosssi-ace
Version:        0.0.5
Release:        %autorelease
Summary:        Provides an HTML template engine
License:        MIT
URL:            https://github.com/yosssi/ace
#!RemoteAsset:  sha256:e19cc49b9738d8498926b97e5bff41f59a84416e389b6ecda9d9266d4ac81a2e
Source0:        https://github.com/yosssi/ace/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

%description
Ace is an HTML template engine for Go. This is inspired by Slim
(http://slim-lang.com/) and Jade (http://jade-lang.com/). This is a
refinement of Gold (http://gold.yoss.si/).

# The command and examples need modules the library does not use.
%prep -a
rm -rf cmd examples

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
