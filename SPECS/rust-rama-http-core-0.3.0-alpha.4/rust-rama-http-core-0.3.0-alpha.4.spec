# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name rama-http-core
%global full_version 0.3.0-alpha.4
%global pkgname rama-http-core-0.3.0-alpha.4

Name:           rust-rama-http-core-0.3.0-alpha.4
Version:        0.3.0
Release:        %autorelease
Summary:        Rust crate "rama-http-core"
License:        MIT OR Apache-2.0
URL:            https://github.com/plabayo/rama
#!RemoteAsset:  sha256:3822be6703e010afec0bcfeb5dbb6e5a3b23ca5689d9b1215b66ce6446653b77
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(ahash-0.8/default) >= 0.8.0
Requires:       crate(atomic-waker-1/default) >= 1.1.0
Requires:       crate(futures-channel-0.3/default) >= 0.3.0
Requires:       crate(httparse-1/default) >= 1.10.0
Requires:       crate(httpdate-1/default) >= 1.0.0
Requires:       crate(indexmap-2/default) >= 2.0.0
Requires:       crate(indexmap-2/std) >= 2.0.0
Requires:       crate(itoa-1/default) >= 1.0.0
Requires:       crate(parking-lot-0.12/default) >= 0.12.0
Requires:       crate(pin-project-lite-0.2/default) >= 0.2.0
Requires:       crate(rama-core-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-http-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-http-types-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-utils-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(slab-0.4/default) >= 0.4.0
Requires:       crate(tokio-1/default) >= 1.48.0
Requires:       crate(tokio-1/io-util) >= 1.48.0
Requires:       crate(tokio-test-0.4/default) >= 0.4.0
Requires:       crate(want-0.3/default) >= 0.3.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/unstable) = %{version}

%description
Source code for takopackized Rust crate "rama-http-core"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
