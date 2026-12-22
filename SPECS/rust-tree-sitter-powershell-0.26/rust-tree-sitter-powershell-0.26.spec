# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name tree-sitter-powershell
%global full_version 0.26.4
%global pkgname tree-sitter-powershell-0.26

Name:           rust-tree-sitter-powershell-0.26
Version:        0.26.4
Release:        %autorelease
Summary:        Rust crate "tree-sitter-powershell"
License:        MIT
URL:            https://github.com/airbus-cert/tree-sitter-powershell
#!RemoteAsset:  sha256:3faf304d44b9ddd4a7d97804bb8de7daf564336dd5a526dc6de5b39238243022
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(cc-1) >= 1.2.0
Requires:       crate(tree-sitter-language-0.1/default) >= 0.1.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "tree-sitter-powershell"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
