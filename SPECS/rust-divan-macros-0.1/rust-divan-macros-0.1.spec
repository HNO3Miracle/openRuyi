# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name divan-macros
%global full_version 0.1.21
%global pkgname divan-macros-0.1

Name:           rust-divan-macros-0.1
Version:        0.1.21
Release:        %autorelease
Summary:        Rust crate "divan-macros"
License:        MIT OR Apache-2.0
URL:            https://github.com/nvzqz/divan
#!RemoteAsset:  sha256:9556bc800956545d6420a640173e5ba7dfa82f38d3ea5a167eb555bc69ac3323
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(proc-macro2-1/default) >= 1.0.0
Requires:       crate(quote-1) >= 1.0.0
Requires:       crate(syn-2/clone-impls) >= 2.0.18
Requires:       crate(syn-2/full) >= 2.0.18
Requires:       crate(syn-2/parsing) >= 2.0.18
Requires:       crate(syn-2/printing) >= 2.0.18
Requires:       crate(syn-2/proc-macro) >= 2.0.18

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "divan-macros"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
